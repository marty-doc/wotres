# one_time_gift.messenger.formatters.service_channel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.messenger.formatters.service_channel
- **Objects:** 75
- **Updated:** 2026-12-02 11:22:16

## Objects

### one_time_gift.messenger.formatters.service_channel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BADGES_BLOCK", 
    "BATTLE_BONUS_X5_TOKEN", 
    "CREW_BONUS_X3_TOKEN", 
    "Currency", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ITEM_TYPES", 
    "MessageData", 
    "OTG_MISSION_TOKEN_PREFIX", 
    "OneTimeGiftAdditionalRewardsReceiveFormatter", 
    "OneTimeGiftCollectorRewardsReceiveFormatter", 
    "OneTimeGiftVehiclesReceiveFormatter", 
    "OneTimeGiftWDRCompensationReceiveFormatter", 
    "R", 
    "ServiceChannelFormatter", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getAchievementFactory", 
    "getCustomizationItem", 
    "getStyle", 
    "text_styles", 
    "vehicles"
  ]
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.BADGES_BLOCK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

playerBadges

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.BATTLE_BONUS_X5_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_bonus_x5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.CREW_BONUS_X3_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

crew_bonus_x3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.Currency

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

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.Currency"
}

**Additional Topics:** Localization and Text, Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.Currency"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.Currency"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.IItemsCache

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

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Social Features and Communication, Vehicles

### one_time_gift.messenger.formatters.service_channel.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### one_time_gift.messenger.formatters.service_channel.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### one_time_gift.messenger.formatters.service_channel.OTG_MISSION_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_mission:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__BREAK_LINE", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__BULLET", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__CURRENCY_ORDER", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__INDENT", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__OTG_MESSAGES", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatAchievements", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatBulletList", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCrewBook", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencies", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencyCount", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCustomization", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatGoodies", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatItems", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatLines", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatPremium", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatSlots", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatTokens", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatVehicles", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__goodiesCache", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__itemsCache", 
    "_TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__OTG_MESSAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** XML and Game Configuration, Progression and Economy, Resources and Configuration, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatBulletList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCrewBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Crew and Skills, Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (currencyName, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatGoodies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatLines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lines)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Vehicles

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_OneTimeGiftCollectorRewardsReceiveFormatter__BREAK_LINE", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__INDENT", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__OTG_MESSAGES", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__TEMPLATE", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__formatAchievements", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__formatLines", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__goodiesCache", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__itemsCache", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__OTG_MESSAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter"
}

**Additional Topics:** XML and Game Configuration, Progression and Economy, Resources and Configuration, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatLines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lines)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_OneTimeGiftVehiclesReceiveFormatter__BREAK_LINE", 
    "_OneTimeGiftVehiclesReceiveFormatter__BULLET", 
    "_OneTimeGiftVehiclesReceiveFormatter__INDENT", 
    "_OneTimeGiftVehiclesReceiveFormatter__SEPARATOR", 
    "_OneTimeGiftVehiclesReceiveFormatter__TEMPLATE", 
    "_OneTimeGiftVehiclesReceiveFormatter__formatVehicles", 
    "_OneTimeGiftVehiclesReceiveFormatter__itemsCache", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Social Features and Communication, Vehicles

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter._OneTimeGiftVehiclesReceiveFormatter__formatVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter"
}

**Additional Topics:** Social Features and Communication, Vehicles

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter"
}

**Additional Topics:** Social Features and Communication, Vehicles

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftWDRCompensationReceiveFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_TEMPLATE"
  ], 
  "bases": [
    "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.getAchievementFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.getCustomizationItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemId, customizationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Social Features and Communication

### one_time_gift.messenger.formatters.service_channel.getStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Social Features and Communication

## Relationships

- one_time_gift.messenger.formatters.service_channel.OneTimeGiftWDRCompensationReceiveFormatter - **INHERITS** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatBulletList (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter.format (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatTokens (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCustomization (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatVehicles (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencies (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencyCount (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatAchievements (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatItems (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatLines (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__OTG_MESSAGES (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatGoodies (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatSlots (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCrewBook (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatPremium (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.fini (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDemountKits (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.clear (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDiscount (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDiscounts (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDemountKit (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.init (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getGoodie (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatAchievements (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter.format (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatLines (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__OTG_MESSAGES (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter.format (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter._OneTimeGiftVehiclesReceiveFormatter__formatVehicles (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.messenger.formatters.service_channel - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- one_time_gift.messenger.formatters.service_channel.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.Currency - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.Currency.currencyExternalName (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.Currency - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.Currency.currencyInternalName (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.Currency - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.Currency.convertExternal (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- one_time_gift.messenger.formatters.service_channel.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.IItemsCache - **DECLARES_PROPERTY** -> one_time_gift.messenger.formatters.service_channel.IItemsCache.waitForSync (Runtime property descriptor)
- one_time_gift.messenger.formatters.service_channel.IItemsCache - **DECLARES_PROPERTY** -> one_time_gift.messenger.formatters.service_channel.IItemsCache.items (Runtime property descriptor)
- one_time_gift.messenger.formatters.service_channel.IItemsCache - **DECLARES_PROPERTY** -> one_time_gift.messenger.formatters.service_channel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- one_time_gift.messenger.formatters.service_channel.IItemsCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IItemsCache.update (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IItemsCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IItemsCache.fini (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IItemsCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IItemsCache.init (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IItemsCache - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.IItemsCache.onDisconnected (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- one_time_gift.messenger.formatters.service_channel.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> one_time_gift.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- one_time_gift.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> one_time_gift.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> one_time_gift.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)