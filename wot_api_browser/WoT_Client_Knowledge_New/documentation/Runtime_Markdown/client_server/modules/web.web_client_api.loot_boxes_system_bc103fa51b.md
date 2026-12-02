# web.web_client_api.loot_boxes_system

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.loot_boxes_system
- **Objects:** 176
- **Updated:** 2026-12-02 11:23:42

## Objects

### web.web_client_api.loot_boxes_system

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/loot_boxes_system/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "Field", 
    "IGuiLoader", 
    "IItemsCache", 
    "ILootBoxSystemController", 
    "ItemPackType", 
    "ItemPackTypeGroup", 
    "LootBoxSystemWebApi", 
    "RES_ICONS", 
    "ViewID", 
    "Views", 
    "ViewsIDs", 
    "W2CSchema", 
    "WebCommandException", 
    "_LootBoxInfo", 
    "_ShowInfoSchema", 
    "_ShowViewSchema", 
    "_isValidViewID", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "mergeNeededBonuses", 
    "processCompensationsWithLootbox", 
    "sanitizeResPath", 
    "viewitems", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.Field"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.Field"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### web.web_client_api.loot_boxes_system.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### web.web_client_api.loot_boxes_system.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics, Platform and System Integration

### web.web_client_api.loot_boxes_system.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

**Additional Topics:** Platform and System Integration, Crew and Skills, Equipment and Consumables, User Interface

### web.web_client_api.loot_boxes_system.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ItemPackType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 92, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.ItemPackTypeGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_LootBoxSystemWebApi__addBonusesInfo", 
    "_LootBoxSystemWebApi__guiLoader", 
    "_LootBoxSystemWebApi__isExistingBonus", 
    "_LootBoxSystemWebApi__itemsCache", 
    "_LootBoxSystemWebApi__lootBoxes", 
    "getHandlers", 
    "getLootBoxInfo", 
    "showBox", 
    "showInfoPage", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi._LootBoxSystemWebApi__addBonusesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotsInfo, eventName, fullInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.LootBoxSystemWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi._LootBoxSystemWebApi__isExistingBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusEntry, bonuses, fullInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.LootBoxSystemWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.LootBoxSystemWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.getLootBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.LootBoxSystemWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.showBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.LootBoxSystemWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.showInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.LootBoxSystemWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### web.web_client_api.loot_boxes_system.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### web.web_client_api.loot_boxes_system.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### web.web_client_api.loot_boxes_system.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, File System and Packages, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, File System and Packages, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### web.web_client_api.loot_boxes_system.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### web.web_client_api.loot_boxes_system.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration

### web.web_client_api.loot_boxes_system.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### web.web_client_api.loot_boxes_system.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.loot_boxes_system.ViewID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTOOPEN", 
    "INFO", 
    "INTRO", 
    "MAIN", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### web.web_client_api.loot_boxes_system.ViewID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.loot_boxes_system.ViewID"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### web.web_client_api.loot_boxes_system.Views

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ViewsResolver__loaders", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.lootbox_system.base.common._ViewsResolver"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### web.web_client_api.loot_boxes_system.ViewsIDs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "OVERLAY", 
    "SHOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### web.web_client_api.loot_boxes_system.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.WebCommandException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Platform and System Integration

### web.web_client_api.loot_boxes_system._LootBoxInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "full_info", 
    "id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system._ShowInfoSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "box_id", 
    "view_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system._ShowViewSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "id", 
    "view_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### web.web_client_api.loot_boxes_system._isValidViewID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### web.web_client_api.loot_boxes_system.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### web.web_client_api.loot_boxes_system.mergeNeededBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses, eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.processCompensationsWithLootbox

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses, eventName, showLootboxCompensation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### web.web_client_api.loot_boxes_system.sanitizeResPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (relPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Platform and System Integration

### web.web_client_api.loot_boxes_system.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### web.web_client_api.loot_boxes_system.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.loot_boxes_system.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- web.web_client_api.loot_boxes_system.ViewsIDs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.loot_boxes_system._ShowViewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.WebCommandException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.boosterIconPath (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getResource (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getFilterNation (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getTokenImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getMapPath (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getSeasonImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getLevelIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getFilterLevel (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getNationFlag (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getBonusIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.Field - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.Field.hasType (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.Field - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ItemPackTypeGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.LootBoxSystemWebApi._LootBoxSystemWebApi__addBonusesInfo (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.getLootBoxInfo (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.LootBoxSystemWebApi._LootBoxSystemWebApi__isExistingBonus (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.showBox (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.showInfoPage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.loot_boxes_system - **EXPOSES_RUNTIME_INSTANCE** -> gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- web.web_client_api.loot_boxes_system._LootBoxInfo - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.useStats (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.eventNames (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.setSetting (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getSetting (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.isActive (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBox (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- web.web_client_api.loot_boxes_system - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.loot_boxes_system.ItemPackType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.loot_boxes_system._ShowInfoSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.IGuiLoader - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.IGuiLoader.entitiesFactory (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.IGuiLoader.scale (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.IGuiLoader.resourceManager (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.IGuiLoader.uiLogger (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.IGuiLoader.formatters (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.IGuiLoader.fini (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.IGuiLoader - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.IGuiLoader.init (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.IGuiLoader - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.IGuiLoader.layoutManager (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.IGuiLoader.windowsManager (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.IGuiLoader.systemLocale (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader - **DECLARES_PROPERTY** -> web.web_client_api.loot_boxes_system.IGuiLoader.tutorial (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.ViewID - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.ViewID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.ViewID - **DECLARES_METHOD** -> web.web_client_api.loot_boxes_system.ViewID._member_type_ (Runtime class dictionary)