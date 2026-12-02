# last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters
- **Objects:** 350
- **Updated:** 2026-12-02 11:20:54

## Objects

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 73, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "ArtefactsSettings", 
    "AwardsPacker", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BattlePassBonusFormatter", 
    "BoostersSettings", 
    "C11BonusArgs", 
    "CrewBooksBonusFormatter", 
    "Currency", 
    "CurtailingAwardsComposer", 
    "CustomizationTooltipContext", 
    "CustomizationsBonusFormatter", 
    "DOSSIER_ACHIEVEMENT_POSTFIX", 
    "DOSSIER_BADGE_POSTFIX", 
    "DossierBonusFormatter", 
    "GUI_ITEM_TYPE", 
    "GoodiesBonusFormatter", 
    "ItemsBonusFormatter", 
    "LABEL_ALIGN", 
    "LSAwardsCustomizationsBonusFormatter", 
    "LSBattlePassBonusFormatter", 
    "LSBonusesAwardsComposer", 
    "LSCreditsBonusFormatter", 
    "LSCrewBooksBonusFormatter", 
    "LSCustomizationsBonusFormatter", 
    "LSDossierBonusFormatter", 
    "LSGoodiesBonusFormatter", 
    "LSItemsBonusFormatter", 
    "LSMetaPremiumDaysBonusFormatter", 
    "LSProgressPointsFormatter", 
    "LSTokenBonusFormatter", 
    "LSTokenBoosterFormatter", 
    "LSVehiclesAwardsBonusFormatter", 
    "LSVehiclesBonusFormatter", 
    "LS_RENT_VEHICLE_TOOLTIP", 
    "PREMIUM_ENTITLEMENTS", 
    "PostProcessTags", 
    "PreformattedBonus", 
    "PremiumDaysBonusFormatter", 
    "ProgressPointsSettings", 
    "ProjectionDecal", 
    "R", 
    "RES_ICONS", 
    "Rarity", 
    "SimpleBonusFormatter", 
    "Style", 
    "TEXT_ALIGNS", 
    "TEXT_FORMATTERS", 
    "TOOLTIPS_CONSTANTS", 
    "TokenBonusFormatter", 
    "VehiclesBonusFormatter", 
    "_IMAGE_FORMAT", 
    "_IMAGE_FORMAT_EXTEND", 
    "absolute_import", 
    "backport", 
    "formatCountLabel", 
    "getDefaultFormattersMap", 
    "getImgName", 
    "getLSBattleResultAwardFormatter", 
    "getLSBattleResultFormattersMap", 
    "getLSMetaAwardFormatter", 
    "getLSMetaAwardsFormattersMap", 
    "getLSMetaFormattersMap", 
    "lzip", 
    "makeTooltip", 
    "namedtuple", 
    "text_styles"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AWARDS_SIZES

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

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ArtefactsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ARTEFACT", 
    "QUEST_PREFIX", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker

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

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker._getBonusFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker.getFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BATTLE_BONUS_X5_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_bonus_x5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_format", 
    "_getImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter"
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter"
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BoostersSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BONUS_NAME", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

C11BonusArgs(bonus, item, c11Item, data)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonus", 
    "c11Item", 
    "data", 
    "item"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new C11BonusArgs object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new C11BonusArgs object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.bonus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.c11Item

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.item

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_format", 
    "_getImages", 
    "_getItems", 
    "_getLabelAlign", 
    "_getUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter"
}

**Additional Topics:** Crew and Skills, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter"
}

**Additional Topics:** Crew and Skills, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter"
}

**Additional Topics:** Crew and Skills, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getLabelAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter"
}

**Additional Topics:** Crew and Skills, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter"
}

**Additional Topics:** Crew and Skills, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency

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

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getShortBonusesData", 
    "_isMergeAllow", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses", 
    "getShortBonusesData"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._packMergedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer.getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationTooltipContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationTooltipContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.showInventoryBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.showOnlyProgressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.skipQuestValidation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_createCustomizationBonus", 
    "_format", 
    "_formatBonusLabel", 
    "_getImage", 
    "_getImages", 
    "_getItemTypeName", 
    "_getUserName", 
    "_makePostprocessTags", 
    "c11n"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._createCustomizationBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus, item, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, c11nItem, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, c11nItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getItemTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, c11nItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, c11nItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._makePostprocessTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, c11nItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DOSSIER_ACHIEVEMENT_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_achievement

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DOSSIER_BADGE_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_badge

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_format", 
    "_getBadgeImages", 
    "_getBadgeTooltipAlias", 
    "_getImages", 
    "_getUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getBadgeImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getBadgeTooltipAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achievement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter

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

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getOverlayIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LABEL_ALIGN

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

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSAwardsCustomizationsBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getUserName"
  ], 
  "bases": [
    "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSAwardsCustomizationsBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, c11nItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSAwardsCustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBattlePassBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.BattlePassBonusFormatter"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBattlePassBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBattlePassBonusFormatter"
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBonus", 
    "_packMergedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer._packMergedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCreditsBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCreditsBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCreditsBonusFormatter"
}

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCrewBooksBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getItems"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.CrewBooksBonusFormatter"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCrewBooksBonusFormatter._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCrewBooksBonusFormatter"
}

**Additional Topics:** Crew and Skills, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ORDER", 
    "_createCustomizationBonus", 
    "_format", 
    "_getOverlayType", 
    "_getPriority", 
    "_getSubtypePriority"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.CustomizationsBonusFormatter"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._createCustomizationBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus, item, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._getSubtypePriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, c11item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSDossierBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_format"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.DossierBonusFormatter"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSDossierBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSDossierBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BOOSTERS_ORDER", 
    "_getBoosterSortKey", 
    "_getBoosters", 
    "_getDemountKitImages", 
    "_getImagesRecertificationForm", 
    "_getMentoringLicenses"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.GoodiesBonusFormatter"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getBoosterSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getDemountKitImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, demountKit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getImagesRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, form)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, form)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_CONSUMABLE_TYPE", 
    "_CREW_BATTLE_BOOSTER_TYPE", 
    "_DEVICE_BATTLE_BOOSTER_TYPE", 
    "_MODERNIZED_DEVICE_TYPE", 
    "_OPTIONAL_DEVICE_TYPE", 
    "_SUBTYPE_ORDER", 
    "_TROPHY_DEVICE_TYPE", 
    "_formatBonusLabel", 
    "_getItemSortKey", 
    "_getItemSubType", 
    "_getItems"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.ItemsBonusFormatter"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._getItemSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSMetaPremiumDaysBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_format"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.PremiumDaysBonusFormatter"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSMetaPremiumDaysBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSMetaPremiumDaysBonusFormatter"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSProgressPointsFormatter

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

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSProgressPointsFormatter._getFormattedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSProgressPointsFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BATTLE_VEHICLE_BONUS_X5_TOKEN_PREFIX1", 
    "_BATTLE_VEHICLE_BONUS_X5_TOKEN_PREFIX2", 
    "_formatComplexToken", 
    "_formatVehicleBattleX5BonusToken", 
    "_getFormattedBonus"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter._formatComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, complexToken, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter._formatVehicleBattleX5BonusToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter._getFormattedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBoosterName", 
    "_getFormattedBonus", 
    "_getParams"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter._getBoosterName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter._getFormattedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter._getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter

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
    "gui.server_events.awards_formatters.VehiclesBonusFormatter"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_appendFormattedVehicle", 
    "_getItems", 
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.VehiclesBonusFormatter"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter._appendFormattedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LS_RENT_VEHICLE_TOOLTIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsRentVehicle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PREMIUM_ENTITLEMENTS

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

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PostProcessTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "IS_PREFIX_BADGE", 
    "IS_SUFFIX_BADGE", 
    "getBadgeTag"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PostProcessTags.getBadgeTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PostProcessTags"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus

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

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getFormattedLabel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getOverlayIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_format", 
    "_getImages", 
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProgressPointsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_ProjectionDecal__getPreviewIcon", 
    "_ProjectionDecal__getPreviewParams", 
    "_ProjectionDecal__previewIcon", 
    "_matchVehicleTags", 
    "canBeMirroredHorizontally", 
    "canBeMirroredOnlyVertically", 
    "canBeMirroredVertically", 
    "direction", 
    "formfactor", 
    "icon", 
    "iconByProgressionLevel", 
    "iconUrl", 
    "iconUrlByProgressionLevel", 
    "isWide", 
    "previewIcon", 
    "previewIconByProgressionLevel", 
    "previewIconRes", 
    "previewIconResByProgressionLevel", 
    "previewIconUrlByProgressionLevel", 
    "scaleFactorId"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Decal"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal._ProjectionDecal__getPreviewIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** User Interface, Vehicle Customization

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal._ProjectionDecal__getPreviewParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** User Interface, Vehicle Customization

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal._matchVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.canBeMirroredHorizontally

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.canBeMirroredOnlyVertically

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.canBeMirroredVertically

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.formfactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.iconByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.iconUrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.iconUrlByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.isWide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** User Interface, Vehicle Customization

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** User Interface, Vehicle Customization, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconRes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** User Interface, Vehicle Customization

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconResByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** User Interface, Vehicle Customization, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconUrlByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** User Interface, Vehicle Customization, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.scaleFactorId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS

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

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Crew and Skills, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, File System and Packages, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Rarity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "FILTERABLE", 
    "LEGENDARY", 
    "RARE", 
    "UI_EFFECT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter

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

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getCompensationReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getLabelAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getLabelFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getOverlayIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._isCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_Style__createOutfit", 
    "_Style__dependenciesByIntCD", 
    "_Style__outfits", 
    "_Style__serialNumber", 
    "_changableTypes", 
    "_itemsCache", 
    "alternateItems", 
    "canBeEditedForVehicle", 
    "changeableSlotTypes", 
    "getAdditionalOutfit", 
    "getAlteredOutfit", 
    "getAlternateItem", 
    "getDependenciesIntCDs", 
    "getDescription", 
    "getOutfit", 
    "getRentInfo", 
    "getUpgradePrice", 
    "iconByProgressionLevel", 
    "iconUrlByProgressionLevel", 
    "is3D", 
    "isEditable", 
    "isEditedForVehicle", 
    "isInstallableOnVehicle", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionPurchasable", 
    "isProgressionRequired", 
    "isProgressionRequiredCanBeEdited", 
    "isProgressive", 
    "isRentable", 
    "isRented", 
    "isWide", 
    "isWithSerialNumber", 
    "maxProgressionLevel", 
    "modelsSet", 
    "rentCount", 
    "serialNumber", 
    "userType", 
    "userTypeID"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style._Style__createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.alternateItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.canBeEditedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.changeableSlotTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getAdditionalOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, season, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getAlteredOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getAlternateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getDependenciesIntCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getUpgradePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentLvl, targetLvl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.iconByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.iconUrlByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.is3D

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isEditable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isEditedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isInstallableOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isItemInstallable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isLockedOnVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressionPurchasable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressionLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressionRequired

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressionRequiredCanBeEdited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isWide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isWithSerialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.maxProgressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.rentCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.userTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter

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

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatBRComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, complexToken, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatBonusToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, complexToken, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatLootBoxToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatPMToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getFormattedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getLootboxIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBox, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getLootboxUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBox)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getTokenImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter.getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesBonusFormatter__hasUniqueIcon", 
    "_appendFormattedVehicle", 
    "_format", 
    "_formatVehicle", 
    "_getImages", 
    "_getItems", 
    "_getLabel", 
    "_getUserName", 
    "_getVehicleLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._VehiclesBonusFormatter__hasUniqueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._appendFormattedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._formatVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getVehicleLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters._IMAGE_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters._IMAGE_FORMAT_EXTEND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

.extend.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.formatCountLabel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getDefaultFormattersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getImgName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getLSBattleResultAwardFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getLSBattleResultFormattersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getLSMetaAwardFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isAwardsScreen=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getLSMetaAwardsFormattersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PostProcessTags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PostProcessTags - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PostProcessTags.getBadgeTag (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.is3D (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.serialNumber (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isEditable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.userTypeID (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isEditedForVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isRentable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isLockedOnVehicle (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.userType (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.changeableSlotTypes (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isWide (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style._Style__createOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getUpgradePrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getAlteredOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.iconUrlByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getDependenciesIntCDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isInstallableOnVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.canBeEditedForVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getAdditionalOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isRented (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getRentInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.rentCount (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressionRequiredCanBeEdited (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isWithSerialNumber (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.modelsSet (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isItemInstallable (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressionPurchasable (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.maxProgressionLevel (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgression (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getAlternateItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressive (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.alternateItems (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.iconByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressionRequired (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCreditsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCreditsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCreditsBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterIconPath (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getResource (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFilterNation (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTokenImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getMapPath (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSeasonImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getLevelIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFilterLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getNationFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBonusIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._VehiclesBonusFormatter__hasUniqueIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._appendFormattedVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._formatVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getVehicleLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSAwardsCustomizationsBonusFormatter - **INHERITS** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSAwardsCustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSAwardsCustomizationsBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getLabelAlign (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSProgressPointsFormatter - **INHERITS** -> gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSProgressPointsFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSProgressPointsFormatter._getFormattedBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BoostersSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.ItemsBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._getItemSubType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._getItemSortKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._getItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.GoodiesBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getImagesRecertificationForm (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getMentoringLicenses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getBoosterSortKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getDemountKitImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getBoosters (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext._make (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext._replace (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext._asdict (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.level (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.context (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus - **INHERITS** -> gui.server_events.awards_formatters._PreformattedBonus (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getFormattedLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getHighlightType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getHighlightIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getOverlayIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSMetaPremiumDaysBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.PremiumDaysBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSMetaPremiumDaysBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSMetaPremiumDaysBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBattlePassBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.BattlePassBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBattlePassBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBattlePassBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker.getFormatters (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker.format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker._getBonusFormatter (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter._getFormattedBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter._formatVehicleBattleX5BonusToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LABEL_ALIGN - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCrewBooksBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.CrewBooksBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCrewBooksBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCrewBooksBonusFormatter._getItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.VehiclesBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.AwardFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getHighlightType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getLabelAlign (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getLabelFormatter (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getOverlayIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._isCompensation (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getCompensationReason (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getHighlightIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Rarity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSDossierBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.DossierBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSDossierBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSDossierBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.VehiclesBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter._getItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter._appendFormattedVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getBadgeTooltipAlias (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getBadgeImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.CustomizationsBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._getOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._getPriority (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._getSubtypePriority (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._createCustomizationBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.formfactor (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal._ProjectionDecal__getPreviewParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.direction (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.scaleFactorId (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.iconUrl (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal._ProjectionDecal__getPreviewIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.canBeMirroredOnlyVertically (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.canBeMirroredHorizontally (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.isWide (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIcon (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconRes (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.icon (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.canBeMirroredVertically (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal._matchVehicleTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.iconUrlByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconUrlByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconResByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.iconByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getHighlightType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter.getTooltip (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getOverlayIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getHighlightIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProgressPointsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer._packBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer._packMergedBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatBonusToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getLootboxIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter.getBonusFactorTooltip (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatExchangeRateToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatPMToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getLootboxUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatBonusLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatResource (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatBRComplexToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getTokenImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatLootBoxToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getFormattedBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.bonus (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs._replace (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.c11Item (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs._asdict (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs._make (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.data (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.item (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._makePostprocessTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getItemTypeName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._createCustomizationBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ArtefactsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency.currencyExternalName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency.currencyInternalName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency.convertExternal (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter - **INHERITS** -> gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter._getParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter._getBoosterName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter._getFormattedBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer - **INHERITS** -> gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getImagesRecertificationForm (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._formatBonusLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getDemountKitImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getMentoringLicenses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getBoosters (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getImages (Runtime class dictionary)