# holiday_ops.gui.server_events.awards_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/holiday_ops.gui.server_events.awards_formatters
- **Objects:** 246
- **Updated:** 2026-12-02 11:19:38

## Objects

### holiday_ops.gui.server_events.awards_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AwardsPacker", 
    "BlueprintBonusFormatter", 
    "BlueprintHOBonusFormatter", 
    "CrewBooksEpicBonusFormatter", 
    "CrewBooksGiftMachineEpicBonusFormatter", 
    "CurrenciesBonusFormatter", 
    "Currency", 
    "CustomizationsNYBonusFormatter", 
    "EPIC_AWARD_SIZE", 
    "GoodiesBonusFormatter", 
    "GoodiesGiftMachineEpicBonusFormatter", 
    "HOCoinBonusFormatter", 
    "HOCurrenciesBonusFormatter", 
    "HOLootBoxBonusFormatter", 
    "HORandomResourceBonusFormatter", 
    "HORentVehiclesBonusFormatter", 
    "HO_RANDOM_RESOURCE", 
    "ItemsBonusFormatter", 
    "ItemsGiftMachineEpicBonusFormatter", 
    "LABEL_ALIGN", 
    "LARGE_AWARD_SIZE", 
    "MEDIUM_AWARD_SIZE", 
    "PREMIUM_ENTITLEMENTS", 
    "PreformattedBonus", 
    "PremiumDaysEpicBonusFormatter", 
    "PremiumDaysGiftMachineEpicBonusFormatter", 
    "PremiumDaysHOEpicBonusFormatter", 
    "QUESTS", 
    "R", 
    "RES_ICONS", 
    "RentVehiclesBonusFormatter", 
    "SimpleBonusFormatter", 
    "SimpleGiftMachineEpicBonusFormatter", 
    "TEXT_FORMATTERS", 
    "TYPE_CHECKING", 
    "TmanTemplateBonusFormatter", 
    "TokenBonusFormatter", 
    "absolute_import", 
    "backport", 
    "formatCountLabel", 
    "getCoinID", 
    "getDefaultFormattersMap", 
    "getHOGiftAwardsPacker", 
    "getHOGiftFormatterMap", 
    "i18n", 
    "text_styles"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.AWARDS_SIZES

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.AwardsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format", 
    "getFormatters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.AwardsPacker._getBonusFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.AwardsPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.AwardsPacker.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.AwardsPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.AwardsPacker.getFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.AwardsPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_format", 
    "_getIcons", 
    "_getLabel", 
    "_getLabelAlign"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._getLabelAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_format", 
    "_getIcons", 
    "_getLabel", 
    "_getLabelAlign"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.BlueprintBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._getLabelAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.CrewBooksBonusFormatter"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.CrewBooksGiftMachineEpicBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.CrewBooksGiftMachineEpicBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.CrewBooksGiftMachineEpicBonusFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getImages", 
    "_getUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.Currency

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### holiday_ops.gui.server_events.awards_formatters.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.Currency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### holiday_ops.gui.server_events.awards_formatters.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.Currency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### holiday_ops.gui.server_events.awards_formatters.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.Currency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getImage", 
    "_makePostprocessTags"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter._getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, c11nItem, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter._makePostprocessTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, c11nItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.EPIC_AWARD_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

s360x270

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_format", 
    "_formatBonusLabel", 
    "_getBoosters", 
    "_getDemountKitImages", 
    "_getImages", 
    "_getImagesRecertificationForm", 
    "_getMentoringLicenses", 
    "_getUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getDemountKitImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, demountKit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, booster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getImagesRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, booster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDemountKitImages", 
    "_getImages", 
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.GoodiesBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter._getDemountKitImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, demountKit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, booster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_format", 
    "_getImages", 
    "_getLabelFormatter", 
    "_getUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._getLabelFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_format", 
    "_getLabelFormatter"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.CurrenciesBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter._getLabelFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.HOLootBoxBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getFormattedBonus"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.HOLootBoxBonusFormatter._getFormattedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOLootBoxBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getLabelFormatter", 
    "_getUserName"
  ], 
  "bases": [
    "holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter._getLabelFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.gui.server_events.awards_formatters.HORentVehiclesBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.RentVehiclesBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.HORentVehiclesBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HORentVehiclesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.HO_RANDOM_RESOURCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hoRandomResource

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_format", 
    "_formatBonusLabel", 
    "_getHighlightIcon", 
    "_getHighlightType", 
    "_getImages", 
    "_getItems", 
    "_getOverlayIcon", 
    "_getOverlayType", 
    "_getUserName", 
    "getTooltip"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getOverlayIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_formatBonusLabel", 
    "_getImages", 
    "_getOverlayType"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.ItemsBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter._getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.LABEL_ALIGN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CENTER", 
    "RIGHT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.LARGE_AWARD_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

large

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.MEDIUM_AWARD_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

medium

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.PREMIUM_ENTITLEMENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getFormattedLabel", 
    "getHighlightIcon", 
    "getHighlightType", 
    "getImage", 
    "getOverlayIcon", 
    "getOverlayType"
  ], 
  "bases": [
    "gui.server_events.awards_formatters._PreformattedBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getFormattedLabel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PreformattedBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PreformattedBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PreformattedBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PreformattedBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getOverlayIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PreformattedBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PreformattedBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.PremiumDaysBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.PremiumDaysGiftMachineEpicBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getUserName"
  ], 
  "bases": [
    "holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.PremiumDaysGiftMachineEpicBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PremiumDaysGiftMachineEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPTIONALDEVICES", 
    "ACTION_MORE_TYPE_VEHICLES", 
    "ACTION_SHORT_BERTHSPRICES", 
    "ACTION_SHORT_CHANGEROLECOST", 
    "ACTION_SHORT_CLANCREATIONCOST", 
    "ACTION_SHORT_CREDITSDROPSKILLSCOST", 
    "ACTION_SHORT_CREDITSTANKMANCOST", 
    "ACTION_SHORT_DROPSKILLS_MIXED", 
    "ACTION_SHORT_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_MIXED", 
    "ACTION_SHORT_EXCHANGERATE", 
    "ACTION_SHORT_FEMALEPASSPORTCHANGECOST", 
    "ACTION_SHORT_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_SHORT_FREEXPTOTMANXPRATE", 
    "ACTION_SHORT_GOLDDROPSKILLSCOST", 
    "ACTION_SHORT_GOLDTANKMANCOST", 
    "ACTION_SHORT_MUL_EQUIPMENTPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICEALL", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICE", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_SHORT_MUL_SHELLPRICE", 
    "ACTION_SHORT_PAIDREMOVALCOST", 
    "ACTION_SHORT_PASSPORTCHANGECOST", 
    "ACTION_SHORT_PREMIUMPACKET14COST", 
    "ACTION_SHORT_PREMIUMPACKET180COST", 
    "ACTION_SHORT_PREMIUMPACKET1COST", 
    "ACTION_SHORT_PREMIUMPACKET30COST", 
    "ACTION_SHORT_PREMIUMPACKET360COST", 
    "ACTION_SHORT_PREMIUMPACKET3COST", 
    "ACTION_SHORT_PREMIUMPACKET7COST", 
    "ACTION_SHORT_PREMIUMPACKET90COST", 
    "ACTION_SHORT_SET_EQUIPMENTPRICE", 
    "ACTION_SHORT_SET_GOODIEPRICE", 
    "ACTION_SHORT_SET_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_SET_PRICEGROUPPRICE", 
    "ACTION_SHORT_SET_SHELLPRICE", 
    "ACTION_SHORT_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_MIXED", 
    "ACTION_SHORT_SLOTSPRICES", 
    "ACTION_SHORT_TANKMEN_MIXED", 
    "ACTION_SHORT_TRADEINSELLPRICEFACTOR", 
    "ACTION_SHORT_VEHICLEBUYPRICE_MORE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_ONE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_TWO", 
    "ACTION_SHORT_VEHICLERENTPRICE_MORE", 
    "ACTION_SHORT_VEHICLERENTPRICE_ONE", 
    "ACTION_SHORT_VEHICLERENTPRICE_TWO", 
    "ACTION_SHORT_WINXPFACTORMODE_ALWAYS", 
    "ACTION_SHORT_WINXPFACTORMODE_DAILY", 
    "ACTION_TIME_FINISH", 
    "ACTION_TIME_LEFT", 
    "BATTLECONDITION_TASK_STATUS_DONE", 
    "BATTLECONDITION_TASK_STATUS_FAILED", 
    "BATTLEPROGRESS_AFTERBATTLERESULT", 
    "BATTLEPROGRESS_ALERTLABEL_REPAIRMODULES", 
    "BATTLEPROGRESS_ALERTLABEL_TITLE", 
    "BATTLEPROGRESS_DAMAGELEFT", 
    "BATTLEPROGRESS_KILLSLEFT", 
    "BATTLEPROGRESS_LIMITEDBYTIME", 
    "BATTLEPROGRESS_POSITION_ADVANTAGE", 
    "BATTLEPROGRESS_POSITION_LEFT", 
    "BATTLEPROGRESS_POSITION_SHORT", 
    "BONUSES_BOOSTERS_NAME", 
    "BONUSES_BPCOIN_DESCRIPTION", 
    "BONUSES_BPTALER_DESCRIPTION", 
    "BONUSES_COMPENSATION", 
    "BONUSES_COMPENSATION_BODY", 
    "BONUSES_COMPENSATION_HEADER", 
    "BONUSES_CREDITS_DESCRIPTION", 
    "BONUSES_CREWBOOK_TEXT", 
    "BONUSES_CREWSKIN_TEXT", 
    "BONUSES_CRYSTAL_DESCRIPTION", 
    "BONUSES_CUSTOMIZATION_VALUE", 
    "BONUSES_DISCOUNT_NAME", 
    "BONUSES_DOSSIER_ACHIVE", 
    "BONUSES_DOSSIER_BADGE", 
    "BONUSES_EQUIPCOIN_DESCRIPTION", 
    "BONUSES_EVENTCOIN_DESCRIPTION", 
    "BONUSES_FREEXPPERSONALRATE", 
    "BONUSES_FREEXP_DESCRIPTION", 
    "BONUSES_GOLDPERSONALRATE", 
    "BONUSES_GOLD_DESCRIPTION", 
    "BONUSES_ITEMS_NAME", 
    "BONUSES_ITEM_ADDITIONBONUS", 
    "BONUSES_ITEM_BERTHS", 
    "BONUSES_ITEM_CREDITSFACTOR", 
    "BONUSES_ITEM_CREWSKIN", 
    "BONUSES_ITEM_FREEXPFACTOR", 
    "BONUSES_ITEM_PREMIUM", 
    "BONUSES_ITEM_PREMIUMPLUS", 
    "BONUSES_ITEM_SLOTS", 
    "BONUSES_ITEM_TANKMAN", 
    "BONUSES_ITEM_TANKMENXP", 
    "BONUSES_ITEM_TANKMENXPFACTOR", 
    "BONUSES_ITEM_TANKMEN_NO_SKILLS", 
    "BONUSES_ITEM_TANKMEN_WITH_SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.QUESTS.getActionDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.QUESTS.getAddBottomVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.QUESTS.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.QUESTS.getDetailsDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleTypeName, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.QUESTS.getTokenTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, File System and Packages

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_format", 
    "_formatRent", 
    "_getRentArgs", 
    "_getRentImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.VehiclesBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._formatRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._getRentArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._getRentImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_format", 
    "_getCompensationReason", 
    "_getHighlightIcon", 
    "_getHighlightType", 
    "_getImages", 
    "_getLabel", 
    "_getLabelAlign", 
    "_getLabelFormatter", 
    "_getOverlayIcon", 
    "_getOverlayType", 
    "_getUserName", 
    "_isCompensation"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.AwardFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getCompensationReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getLabelAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getLabelFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getOverlayIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._isCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getImages", 
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_TmanTemplateBonusFormatter__formatTmanTemplateToken", 
    "_format"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter._TmanTemplateBonusFormatter__formatTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, _, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_TokenBonusFormatter__getBRProgressionTooltip", 
    "_TokenBonusFormatter__getBonusFactorImages", 
    "_format", 
    "_formatBRComplexToken", 
    "_formatBonusLabel", 
    "_formatBonusToken", 
    "_formatComplexToken", 
    "_formatExchangeRateToken", 
    "_formatLootBoxToken", 
    "_formatPMToken", 
    "_formatResource", 
    "_getFormattedBonus", 
    "_getLootboxIcon", 
    "_getLootboxUserName", 
    "_getTokenImages", 
    "_getUserName", 
    "eventsCache", 
    "getBonusFactorTooltip", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, complexToken, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, complexToken, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatPMToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBox, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBox)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getTokenImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.formatCountLabel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.getCoinID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.getDefaultFormattersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.getHOGiftAwardsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.awards_formatters.getHOGiftFormatterMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HORentVehiclesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.RentVehiclesBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.HORentVehiclesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.HORentVehiclesBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getResource (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFilterNation (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTokenImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getMapPath (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSeasonImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getLevelIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFilterLevel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getNationFlag (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBonusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._getIcons (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._getLabelAlign (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.ItemsBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter._getOverlayType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter._formatBonusLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.GoodiesBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter._getDemountKitImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.CrewBooksBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.Currency - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.Currency.currencyExternalName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.Currency - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.Currency.currencyInternalName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.Currency - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.Currency.convertExternal (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._getLabelFormatter (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter._TmanTemplateBonusFormatter__formatTmanTemplateToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.PremiumDaysBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.CurrenciesBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter._getLabelFormatter (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus - **INHERITS** -> gui.server_events.awards_formatters._PreformattedBonus (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getFormattedLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getHighlightType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getHighlightIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getOverlayIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getOverlayType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PremiumDaysGiftMachineEpicBonusFormatter - **INHERITS** -> holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.PremiumDaysGiftMachineEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.PremiumDaysGiftMachineEpicBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- holiday_ops.gui.server_events.awards_formatters.AwardsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.AwardsPacker - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.AwardsPacker.getFormatters (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.AwardsPacker - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.AwardsPacker.format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.AwardsPacker - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.AwardsPacker._getBonusFormatter (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.LABEL_ALIGN - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.VehiclesBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._formatRent (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._getRentImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._getRentArgs (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.AwardFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getOverlayType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getHighlightType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getLabelAlign (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getLabelFormatter (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getOverlayIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._isCompensation (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getCompensationReason (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getHighlightIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter - **INHERITS** -> holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter._getLabelFormatter (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter._makePostprocessTags (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter._getImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getOverlayType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getHighlightType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter.getTooltip (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getOverlayIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getItems (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getHighlightIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatPMToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatResource (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getTokenImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOLootBoxBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.HOLootBoxBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.HOLootBoxBonusFormatter._getFormattedBonus (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.QUESTS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.QUESTS.getDetailsDossier (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.QUESTS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.QUESTS.getTokenTitle (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.QUESTS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.QUESTS.getBonusName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.QUESTS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.QUESTS.getActionDescription (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.QUESTS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.QUESTS.getAddBottomVehType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.CrewBooksGiftMachineEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.CrewBooksGiftMachineEpicBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.CrewBooksGiftMachineEpicBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getImagesRecertificationForm (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._formatBonusLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getDemountKitImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getMentoringLicenses (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getBoosters (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.BlueprintBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._getIcons (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter - **DECLARES_METHOD** -> holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._getLabelAlign (Runtime class dictionary)