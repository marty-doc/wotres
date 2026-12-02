# gui.server_events.awards_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.awards_formatters
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:04

## Objects

### gui.server_events.awards_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/awards_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 159, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AWARD_IMAGES", 
    "AwardFormatter", 
    "AwardsPacker", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BR_PROGRESSION_TOKEN", 
    "Badge", 
    "BadgesGroupBonusFormatter", 
    "BattlePassBonusFormatter", 
    "BattlePassEpicBonusFormatter", 
    "BlueprintBonusFormatter", 
    "BlueprintGroupBonusFormatter", 
    "BlueprintGroupEpicBonusFormatter", 
    "COMPLETION_TOKENS_SIZES", 
    "CONST_CONTAINER", 
    "CREW_BONUS_X3_TOKEN", 
    "CompletionTokensBonusFormatter", 
    "CountableIntegralBonusFormatter", 
    "CrewBooksBonusFormatter", 
    "CrewBooksEpicBonusFormatter", 
    "CrewSkinsBonusFormatter", 
    "CrewSkinsCompensationFormatter", 
    "CrystalEpicBonusFormatter", 
    "CurrenciesBonusFormatter", 
    "Currency", 
    "CustomizationTooltipContext", 
    "CustomizationUnlockFormatter", 
    "CustomizationsBonusFormatter", 
    "DossierBonusFormatter", 
    "EPIC_AWARD_SIZE", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "EmptyFormatter", 
    "EntitlementFormatter", 
    "EpicAbilityPtsFormatter", 
    "EpicDossierBonusFormatter", 
    "EpicItemsBonusFormatter", 
    "EventBoardsDossierBonusFormatter", 
    "FreeTokensBonusFormatter", 
    "GOLD_MISSION", 
    "GUIItem", 
    "GUI_ITEM_TYPE", 
    "GoodiesBonusFormatter", 
    "GoodiesEpicBattleBonusFormatter", 
    "GoodiesEpicBonusFormatter", 
    "ICONS_SIZES", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "InstructionEpicBattleBonusFormatter", 
    "ItemsBonusFormatter", 
    "ItemsEpicBonusFormatter", 
    "LABEL_ALIGN", 
    "LOOTBOX_TOKEN_PREFIX", 
    "LoyalServiceBonusFormatter", 
    "MENTORING_LICENSE_GOODIE_ID", 
    "OperationCustomizationsBonusFormatter", 
    "PACK_RENT_VEHICLES_BONUS", 
    "PM_BRANCH", 
    "PREMIUM_ENTITLEMENTS", 
    "PersonalMissionsVehiclesFormatter", 
    "PostProcessTags", 
    "PreformattedBonus", 
    "PremiumDaysBonusFormatter", 
    "PremiumDaysEpicBonusFormatter", 
    "PremiumDaysMarathonFormatter", 
    "QUESTS", 
    "QuestsBonusComposer", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "REQ_CRITERIA", 
    "RESOURCE_TOKEN_PREFIX", 
    "RES_ICONS", 
    "RankedCustomizationsBonusFormatter", 
    "RankedItemsBonusFormatter", 
    "RankedPointFormatter", 
    "RankedSelectableAwardFormatter", 
    "RankedVehiclesBonusFormatter", 
    "Rarity", 
    "RentVehiclesBonusFormatter", 
    "SLOT_HIGHLIGHT_TYPES", 
    "SeniorityPremiumDaysBonusFormatter", 
    "SimpleBonusFormatter", 
    "TEXT_ALIGNS", 
    "TEXT_FORMATTERS", 
    "TOKEN_SIZES", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "TYPE_CHECKING", 
    "TankmenBonusFormatter", 
    "TankmenMarathonRewardBonusFormatter", 
    "TankwomanBonusFormatter", 
    "TmanTemplateBonusFormatter", 
    "TokenBonusFormatter", 
    "UniversalPremiumDaysBonusFormatter", 
    "VehiclesBonusFormatter", 
    "VehiclesCompensationFormatter", 
    "YEAR_POINTS_TOKEN", 
    "_PreformattedBonus", 
    "_getMultiplierFormatter", 
    "_logger", 
    "backport", 
    "ceil", 
    "dependency", 
    "findFirst", 
    "formatCountLabel", 
    "formatTimeLabel", 
    "getAnniversaryPacker", 
    "getBattlePassAwardsPacker", 
    "getBattlePassFormatterMap", 
    "getCompensationFormattersMap", 
    "getDefaultAwardFormatter", 
    "getDefaultFormattersMap", 
    "getEpicAwardFormatter", 
    "getEpicFormattersMap", 
    "getEpicSetFormattersMap", 
    "getEpicViewAwardPacker", 
    "getEventBoardsAwardPacker", 
    "getEventBoardsFormattersMap", 
    "getItemIconName", 
    "getLootboxesAwardsPacker", 
    "getLootboxesFormatterMap", 
    "getMarathonRewardScreenPacker", 
    "getMarathonRewardScrenFormatterMap", 
    "getMentoringLicenseImages", 
    "getMissionsDefaultAwardFormatter", 
    "getMissionsDefaultFormatterMap", 
    "getOperationPacker", 
    "getOperationPackerMapping", 
    "getPackRentVehiclesAwardPacker", 
    "getPackRentVehiclesFormattersMap", 
    "getPersonalMissionAwardPacker", 
    "getPersonalMissionsOperationTooltipsPacker", 
    "getPostBattleAwardsPacker", 
    "getPostBattleFormatterMap", 
    "getRankedAwardsPacker", 
    "getRankedFormatterMap", 
    "getRecertificationFormImages", 
    "getRecruitInfo", 
    "getRoleUserName", 
    "getRoyaleAwardsPacker", 
    "getRoyaleFormatterMap", 
    "getTextResource", 
    "i18n", 
    "isPMPoints", 
    "localizedFullName", 
    "logging", 
    "makeTooltip", 
    "namedtuple", 
    "parseComplexToken", 
    "text_styles", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.AwardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_format", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.AwardFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.AwardFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.AwardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.AwardFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.BattlePassBonusFormatter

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.BattlePassBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.BattlePassBonusFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.BattlePassBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.BattlePassBonusFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.BlueprintGroupEpicBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getIcons", 
    "_getLabelFormatter"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.BlueprintGroupBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.BlueprintGroupEpicBonusFormatter._getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.BlueprintGroupEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.BlueprintGroupEpicBonusFormatter._getLabelFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.BlueprintGroupEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CrewBooksBonusFormatter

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CrewBooksBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.CrewBooksBonusFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CrewBooksBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.CrewBooksBonusFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CrewBooksBonusFormatter._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.CrewBooksBonusFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CrewBooksBonusFormatter._getLabelAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.CrewBooksBonusFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CrewBooksBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.CrewBooksBonusFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CrewSkinsCompensationFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_format", 
    "_formatBonusLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.CrewSkinsBonusFormatter"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CrewSkinsCompensationFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.CrewSkinsCompensationFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CrewSkinsCompensationFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, _, compensatedNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.CrewSkinsCompensationFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CrystalEpicBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getImages", 
    "_getLabelFormatter"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CrystalEpicBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.CrystalEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CrystalEpicBonusFormatter._getLabelFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.CrystalEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CustomizationTooltipContext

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CustomizationTooltipContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CustomizationTooltipContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationTooltipContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CustomizationTooltipContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationTooltipContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CustomizationTooltipContext.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CustomizationTooltipContext.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CustomizationTooltipContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CustomizationTooltipContext.showInventoryBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CustomizationTooltipContext.showOnlyProgressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CustomizationTooltipContext.skipQuestValidation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.CustomizationTooltipContext.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.EPIC_AWARD_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

s360x270

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.EntitlementFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EntitlementFormatter__formatEntitlement", 
    "_format", 
    "_getImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.EntitlementFormatter._EntitlementFormatter__formatEntitlement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.EntitlementFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.EntitlementFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.EntitlementFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.EntitlementFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.EntitlementFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.EpicAbilityPtsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_format", 
    "_formatBonusLabel", 
    "_getImages", 
    "_getLabelAlign"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.EpicAbilityPtsFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.EpicAbilityPtsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.EpicAbilityPtsFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.EpicAbilityPtsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.EpicAbilityPtsFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.EpicAbilityPtsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.EpicAbilityPtsFormatter._getLabelAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.EpicAbilityPtsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.EpicDossierBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.DossierBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.EpicDossierBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.EpicDossierBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.GUIItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_compare", 
    "_intCD", 
    "_strCD", 
    "innationID", 
    "intCD", 
    "intCDO", 
    "itemTypeID", 
    "itemTypeName", 
    "itemsFactory", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "strCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.GUIItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.GUIItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.GUIItem.innationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.GUIItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.GUIItem.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.GUIItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.GUIItem.intCDO

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.GUIItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.GUIItem.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.server_events.awards_formatters.GUIItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.GUIItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.GUIItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.GUIItem.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.GUIItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.GUIItem.nationName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.GUIItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.GUIItem.nationUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.GUIItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.GUIItem.strCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.GUIItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.awards_formatters.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.server_events.awards_formatters.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.server_events.awards_formatters.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Events and Handlers

### gui.server_events.awards_formatters.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.awards_formatters.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.awards_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_format", 
    "_getGiftsCount", 
    "_getImages", 
    "_getLabel", 
    "_getTokenName", 
    "_getType", 
    "_offersProvider"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter._getGiftsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter._getTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter._getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.MENTORING_LICENSE_GOODIE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13616

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.awards_formatters.PACK_RENT_VEHICLES_BONUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

packRentVehicleBonus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.PostProcessTags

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.server_events.awards_formatters.PostProcessTags.getBadgeTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.PostProcessTags"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter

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

### gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.awards_formatters.PremiumDaysMarathonFormatter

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
    "gui.server_events.awards_formatters.PremiumDaysBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.awards_formatters.PremiumDaysMarathonFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.PremiumDaysMarathonFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.awards_formatters.PremiumDaysMarathonFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.PremiumDaysMarathonFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.awards_formatters.RES_ICONS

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

### gui.server_events.awards_formatters.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.awards_formatters.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.awards_formatters.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.awards_formatters.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.awards_formatters.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.server_events.awards_formatters.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.awards_formatters.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.awards_formatters.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.awards_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.awards_formatters.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.awards_formatters.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.awards_formatters.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.awards_formatters.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.awards_formatters.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.SLOT_HIGHLIGHT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_BIG", 
    "BATTLE_BOOSTER_CREW_REPLACE", 
    "BATTLE_BOOSTER_CREW_REPLACE_BIG", 
    "BATTLE_BOOSTER_NAME", 
    "BUILT_IN_EQUIPMENT", 
    "BUILT_IN_EQUIPMENT_BIG", 
    "EQUIPMENT_MODERNIZED", 
    "EQUIPMENT_MODERNIZED_BIG", 
    "EQUIPMENT_PLUS", 
    "EQUIPMENT_PLUS_BIG", 
    "EQUIPMENT_TROPHY", 
    "EQUIPMENT_TROPHY_BASIC", 
    "EQUIPMENT_TROPHY_BASIC_BIG", 
    "EQUIPMENT_TROPHY_BIG", 
    "EQUIPMENT_TROPHY_UPGRADED", 
    "EQUIPMENT_TROPHY_UPGRADED_BIG", 
    "NO_HIGHLIGHT", 
    "OPTIONAL_DEVICE_NAME", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_BIG_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BIG_OVERLAY_PADDING_TOP", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_TOP", 
    "TOOLTIP_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_OVERLAY_PADDING_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.SeniorityPremiumDaysBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_SeniorityPremiumDaysBonusFormatter__PREMIUM_DAYS_ICONS", 
    "_format", 
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.PremiumDaysBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.awards_formatters.SeniorityPremiumDaysBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.SeniorityPremiumDaysBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.awards_formatters.SeniorityPremiumDaysBonusFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.SeniorityPremiumDaysBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.awards_formatters.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TOOLTIPS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.server_events.awards_formatters.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.TankwomanBonusFormatter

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.TankwomanBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TankwomanBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.TankwomanBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, imageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.awards_formatters.TankwomanBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.YEAR_POINTS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rb2021

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters._logger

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.awards_formatters.formatTimeLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hours)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.getDefaultAwardFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.getEpicFormattersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.getEventBoardsAwardPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.getLootboxesFormatterMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.getMissionsDefaultFormatterMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.getOperationPackerMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.awards_formatters.getPackRentVehiclesAwardPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.getPackRentVehiclesFormattersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.awards_formatters.getPersonalMissionAwardPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.getPostBattleAwardsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.getRecertificationFormImages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.isPMPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.localizedFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewSkin)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.awards_formatters.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.awards_formatters.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.level (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.server_events.awards_formatters.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.EntitlementFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.EntitlementFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EntitlementFormatter._EntitlementFormatter__formatEntitlement (Runtime class dictionary)
- gui.server_events.awards_formatters.EntitlementFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EntitlementFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.EntitlementFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EntitlementFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.PostProcessTags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.awards_formatters.PostProcessTags - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PostProcessTags.getBadgeTag (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getResource (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.server_events.awards_formatters - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.server_events.awards_formatters.CrewBooksBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.CrewBooksBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrewBooksBonusFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.CrewBooksBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrewBooksBonusFormatter._getItems (Runtime class dictionary)
- gui.server_events.awards_formatters.CrewBooksBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrewBooksBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.CrewBooksBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrewBooksBonusFormatter._getLabelAlign (Runtime class dictionary)
- gui.server_events.awards_formatters.CrewBooksBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrewBooksBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.AwardFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.AwardFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.AwardFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.AwardFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.AwardFormatter.format (Runtime class dictionary)
- gui.server_events.awards_formatters.SeniorityPremiumDaysBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.PremiumDaysBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.SeniorityPremiumDaysBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SeniorityPremiumDaysBonusFormatter._getLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.SeniorityPremiumDaysBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SeniorityPremiumDaysBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.CrystalEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.CrystalEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrystalEpicBonusFormatter._getLabelFormatter (Runtime class dictionary)
- gui.server_events.awards_formatters.CrystalEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrystalEpicBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.TankwomanBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.TankwomanBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TankwomanBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.TankwomanBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TankwomanBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.SLOT_HIGHLIGHT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.CrewSkinsCompensationFormatter - **INHERITS** -> gui.server_events.awards_formatters.CrewSkinsBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.CrewSkinsCompensationFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrewSkinsCompensationFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.CrewSkinsCompensationFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrewSkinsCompensationFormatter._formatBonusLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter._getType (Runtime class dictionary)
- gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter._getTokenName (Runtime class dictionary)
- gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter._getGiftsCount (Runtime class dictionary)
- gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter._getLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.InstructionEpicBattleBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.start (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.init (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.update (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.awards_formatters.IEventsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationTooltipContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.awards_formatters.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.server_events.awards_formatters.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.server_events.awards_formatters.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.server_events.awards_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.server_events.awards_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.server_events.awards_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.server_events.awards_formatters.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.server_events.awards_formatters.BattlePassBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.BattlePassBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BattlePassBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.BattlePassBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BattlePassBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.PremiumDaysBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.EpicAbilityPtsFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.EpicAbilityPtsFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EpicAbilityPtsFormatter._formatBonusLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.EpicAbilityPtsFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EpicAbilityPtsFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.EpicAbilityPtsFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EpicAbilityPtsFormatter._getLabelAlign (Runtime class dictionary)
- gui.server_events.awards_formatters.EpicAbilityPtsFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EpicAbilityPtsFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.EpicDossierBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.DossierBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.EpicDossierBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EpicDossierBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.PremiumDaysMarathonFormatter - **INHERITS** -> gui.server_events.awards_formatters.PremiumDaysBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.PremiumDaysMarathonFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PremiumDaysMarathonFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.PremiumDaysMarathonFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PremiumDaysMarathonFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.GUIItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.GUIItem - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.GUIItem.itemTypeName (Runtime property descriptor)
- gui.server_events.awards_formatters.GUIItem - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.GUIItem.itemTypeID (Runtime property descriptor)
- gui.server_events.awards_formatters.GUIItem - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.GUIItem.nationName (Runtime property descriptor)
- gui.server_events.awards_formatters.GUIItem - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.GUIItem.strCD (Runtime property descriptor)
- gui.server_events.awards_formatters.GUIItem - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.GUIItem.nationUserName (Runtime property descriptor)
- gui.server_events.awards_formatters.GUIItem - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.GUIItem.intCD (Runtime property descriptor)
- gui.server_events.awards_formatters.GUIItem - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GUIItem._compare (Runtime class dictionary)
- gui.server_events.awards_formatters.GUIItem - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.GUIItem.intCDO (Runtime property descriptor)
- gui.server_events.awards_formatters.GUIItem - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.GUIItem.nationID (Runtime property descriptor)
- gui.server_events.awards_formatters.GUIItem - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.GUIItem.innationID (Runtime property descriptor)
- gui.server_events.awards_formatters.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.buyItems (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.fini (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.createCtx (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getStyles (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.init (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getPaints (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getItems (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getCtx (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.server_events.awards_formatters.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ICustomizationService.sellItem (Runtime class dictionary)
- gui.server_events.awards_formatters.BlueprintGroupEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.BlueprintGroupBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.BlueprintGroupEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BlueprintGroupEpicBonusFormatter._getLabelFormatter (Runtime class dictionary)
- gui.server_events.awards_formatters.BlueprintGroupEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BlueprintGroupEpicBonusFormatter._getIcons (Runtime class dictionary)
- gui.server_events.awards_formatters - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.server_events.awards_formatters.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.stop (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.update (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.fini (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.init (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.start (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.server_events.awards_formatters.IOffersDataProvider - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.server_events.awards_formatters.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.server_events.awards_formatters - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.server_events.awards_formatters.DossierBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.DossierBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.DossierBonusFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.DossierBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.DossierBonusFormatter._getBadgeTooltipAlias (Runtime class dictionary)
- gui.server_events.awards_formatters.DossierBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.DossierBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.DossierBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.DossierBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.DossierBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.DossierBonusFormatter._getBadgeImages (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationUnlockFormatter - **INHERITS** -> gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.CustomizationUnlockFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CustomizationUnlockFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.CurrenciesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.CurrenciesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CurrenciesBonusFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.CurrenciesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CurrenciesBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.OperationCustomizationsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.CustomizationsBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.OperationCustomizationsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.OperationCustomizationsBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.BlueprintGroupBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.BlueprintBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.BlueprintGroupBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BlueprintGroupBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.LoyalServiceBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.DossierBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.LoyalServiceBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.LoyalServiceBonusFormatter._getBadgeTooltipAlias (Runtime class dictionary)
- gui.server_events.awards_formatters.LoyalServiceBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.LoyalServiceBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.awards_formatters.QuestsBonusComposer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.QuestsBonusComposer - **DECLARES_METHOD** -> gui.server_events.awards_formatters.QuestsBonusComposer._packBonuses (Runtime class dictionary)
- gui.server_events.awards_formatters.QuestsBonusComposer - **DECLARES_METHOD** -> gui.server_events.awards_formatters.QuestsBonusComposer.getFormattedBonuses (Runtime class dictionary)
- gui.server_events.awards_formatters.QuestsBonusComposer - **DECLARES_METHOD** -> gui.server_events.awards_formatters.QuestsBonusComposer.addFormatter (Runtime class dictionary)
- gui.server_events.awards_formatters.QuestsBonusComposer - **DECLARES_METHOD** -> gui.server_events.awards_formatters.QuestsBonusComposer.getPreformattedBonuses (Runtime class dictionary)
- gui.server_events.awards_formatters.QuestsBonusComposer - **DECLARES_METHOD** -> gui.server_events.awards_formatters.QuestsBonusComposer._packBonus (Runtime class dictionary)
- gui.server_events.awards_formatters.CompletionTokensBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.CompletionTokensBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CompletionTokensBonusFormatter._getTooltip (Runtime class dictionary)
- gui.server_events.awards_formatters.CompletionTokensBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CompletionTokensBonusFormatter._getUniqueName (Runtime class dictionary)
- gui.server_events.awards_formatters.CompletionTokensBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CompletionTokensBonusFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.CompletionTokensBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CompletionTokensBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.CompletionTokensBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CompletionTokensBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.server_events.awards_formatters.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.awards_formatters.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedItemsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.ItemsBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.RankedItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedItemsBonusFormatter._getHighlightType (Runtime class dictionary)
- gui.server_events.awards_formatters.TankmenBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.TankmenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TankmenBonusFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.TankmenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TankmenBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.TankmenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TankmenBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.TOKEN_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.awards_formatters.PremiumDaysBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.PremiumDaysBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PremiumDaysBonusFormatter._getLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.PremiumDaysBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PremiumDaysBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.PremiumDaysBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PremiumDaysBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.LABEL_ALIGN - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.awards_formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.server_events.awards_formatters.TankmenMarathonRewardBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.TankmenBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.TankmenMarathonRewardBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TankmenMarathonRewardBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedVehiclesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.VehiclesBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.RankedVehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedVehiclesBonusFormatter._getLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedVehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedVehiclesBonusFormatter._getLabelFormatter (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedVehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedVehiclesBonusFormatter._getVehicleLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.BadgesGroupBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.BadgesGroupBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BadgesGroupBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.BadgesGroupBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BadgesGroupBonusFormatter._BadgesGroupBonusFormatter__badgesTooltipData (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getThumbnailIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getBadgeVO (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.isNew (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getBigIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.isPrefixLayout (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge._Badge__checkLayout (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getSmallIconById (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.isObsolete (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getUserDescription (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getIconPostfix (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getWeight (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.isSuffixLayout (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getName (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.hasDynamicContent (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getAwardBadgeIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge._Badge__checkType (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getSmallIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge._Badge__getIconPath (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getLongUserDescription (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getBadgeIDFromIconPath (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getSuffixSmallIconByID (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getHighlightIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge._compare (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getHugeIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.isCollapsible (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getSuffixSmallIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getShortUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.isVisibleAsAchievable (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getIconX320 (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getBigIconById (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getIconX110 (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getBadgeClass (Runtime class dictionary)
- gui.server_events.awards_formatters.Badge - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Badge.getDynamicContent (Runtime class dictionary)
- gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.CrewBooksBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.PersonalMissionsVehiclesFormatter - **INHERITS** -> gui.server_events.awards_formatters.VehiclesBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.PersonalMissionsVehiclesFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PersonalMissionsVehiclesFormatter._getLabelFormatter (Runtime class dictionary)
- gui.server_events.awards_formatters.EpicItemsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.ItemsBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.EpicItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EpicItemsBonusFormatter._getOverlayType (Runtime class dictionary)
- gui.server_events.awards_formatters.EpicItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EpicItemsBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.EpicItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EpicItemsBonusFormatter._getOverlayIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.TmanTemplateBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.TmanTemplateBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TmanTemplateBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.TmanTemplateBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TmanTemplateBonusFormatter._TmanTemplateBonusFormatter__formatTmanTemplateToken (Runtime class dictionary)
- gui.server_events.awards_formatters.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.awards_formatters.Currency - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Currency.currencyExternalName (Runtime class dictionary)
- gui.server_events.awards_formatters.Currency - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Currency.currencyInternalName (Runtime class dictionary)
- gui.server_events.awards_formatters.Currency - **DECLARES_METHOD** -> gui.server_events.awards_formatters.Currency.convertExternal (Runtime class dictionary)
- gui.server_events.awards_formatters.BlueprintBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.BlueprintBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BlueprintBonusFormatter._getLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.BlueprintBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BlueprintBonusFormatter._getIcons (Runtime class dictionary)
- gui.server_events.awards_formatters.BlueprintBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BlueprintBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.BlueprintBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BlueprintBonusFormatter._getLabelAlign (Runtime class dictionary)
- gui.server_events.awards_formatters.EventBoardsDossierBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.DossierBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.EventBoardsDossierBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EventBoardsDossierBonusFormatter._getBadgeTooltipAlias (Runtime class dictionary)
- gui.server_events.awards_formatters.PreformattedBonus - **INHERITS** -> gui.server_events.awards_formatters._PreformattedBonus (Runtime class __bases__)
- gui.server_events.awards_formatters.PreformattedBonus - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PreformattedBonus.getFormattedLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.PreformattedBonus - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PreformattedBonus.getHighlightType (Runtime class dictionary)
- gui.server_events.awards_formatters.PreformattedBonus - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PreformattedBonus.getHighlightIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.PreformattedBonus - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PreformattedBonus.getOverlayIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.PreformattedBonus - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PreformattedBonus.getOverlayType (Runtime class dictionary)
- gui.server_events.awards_formatters.PreformattedBonus - **DECLARES_METHOD** -> gui.server_events.awards_formatters.PreformattedBonus.getImage (Runtime class dictionary)
- gui.server_events.awards_formatters.ICONS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.awards_formatters.GoodiesEpicBattleBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.GoodiesEpicBattleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesEpicBattleBonusFormatter._getLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesEpicBattleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesEpicBattleBonusFormatter._isMentoringLicenseBonus (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesEpicBattleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesEpicBattleBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesEpicBattleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesEpicBattleBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesEpicBattleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesEpicBattleBonusFormatter._getSpecialAlias (Runtime class dictionary)
- gui.server_events.awards_formatters - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.server_events.awards_formatters.CrewSkinsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.CrewSkinsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrewSkinsBonusFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.CrewSkinsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrewSkinsBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.CrewSkinsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrewSkinsBonusFormatter._getLabelAlign (Runtime class dictionary)
- gui.server_events.awards_formatters.CrewSkinsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CrewSkinsBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedSelectableAwardFormatter - **INHERITS** -> gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.RankedSelectableAwardFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedSelectableAwardFormatter._RankedSelectableAwardFormatter__getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedSelectableAwardFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedSelectableAwardFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedSelectableAwardFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedSelectableAwardFormatter._RankedSelectableAwardFormatter__getCountForLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.AwardsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.AwardsPacker - **DECLARES_METHOD** -> gui.server_events.awards_formatters.AwardsPacker.getFormatters (Runtime class dictionary)
- gui.server_events.awards_formatters.AwardsPacker - **DECLARES_METHOD** -> gui.server_events.awards_formatters.AwardsPacker.format (Runtime class dictionary)
- gui.server_events.awards_formatters.AwardsPacker - **DECLARES_METHOD** -> gui.server_events.awards_formatters.AwardsPacker._getBonusFormatter (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedCustomizationsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.CustomizationsBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.RankedCustomizationsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedCustomizationsBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.awards_formatters.RentVehiclesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.VehiclesBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.RentVehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RentVehiclesBonusFormatter._formatRent (Runtime class dictionary)
- gui.server_events.awards_formatters.RentVehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RentVehiclesBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.RentVehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RentVehiclesBonusFormatter._getRentImages (Runtime class dictionary)
- gui.server_events.awards_formatters.RentVehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RentVehiclesBonusFormatter._getRentArgs (Runtime class dictionary)
- gui.server_events.awards_formatters.FreeTokensBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.FreeTokensBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.FreeTokensBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.FreeTokensBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.FreeTokensBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.AwardFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SimpleBonusFormatter._getOverlayType (Runtime class dictionary)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SimpleBonusFormatter._getHighlightType (Runtime class dictionary)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SimpleBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SimpleBonusFormatter._getLabelAlign (Runtime class dictionary)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SimpleBonusFormatter._getLabelFormatter (Runtime class dictionary)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SimpleBonusFormatter._getOverlayIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SimpleBonusFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SimpleBonusFormatter._isCompensation (Runtime class dictionary)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SimpleBonusFormatter._getLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SimpleBonusFormatter._getCompensationReason (Runtime class dictionary)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SimpleBonusFormatter._getHighlightIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.SimpleBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedPointFormatter - **INHERITS** -> gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.RankedPointFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedPointFormatter._RankedPointFormatter__getImagePath (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedPointFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedPointFormatter._RankedPointFormatter__getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedPointFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedPointFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedPointFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedPointFormatter._RankedPointFormatter__formatRankedPointToken (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedPointFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedPointFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.RankedPointFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.RankedPointFormatter._getLabelAlign (Runtime class dictionary)
- gui.server_events.awards_formatters.Rarity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.VehiclesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.VehiclesBonusFormatter._VehiclesBonusFormatter__hasUniqueIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.VehiclesBonusFormatter._appendFormattedVehicle (Runtime class dictionary)
- gui.server_events.awards_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.VehiclesBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.VehiclesBonusFormatter._formatVehicle (Runtime class dictionary)
- gui.server_events.awards_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.VehiclesBonusFormatter._getVehicleLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.VehiclesBonusFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.VehiclesBonusFormatter._getItems (Runtime class dictionary)
- gui.server_events.awards_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.VehiclesBonusFormatter._getLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.VehiclesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.VehiclesBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.awards_formatters.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.awards_formatters.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.IItemsCache.items (Runtime property descriptor)
- gui.server_events.awards_formatters.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.awards_formatters.IItemsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IItemsCache.update (Runtime class dictionary)
- gui.server_events.awards_formatters.IItemsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.awards_formatters.IItemsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IItemsCache.init (Runtime class dictionary)
- gui.server_events.awards_formatters.IItemsCache - **DECLARES_METHOD** -> gui.server_events.awards_formatters.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.awards_formatters.EmptyFormatter - **INHERITS** -> gui.server_events.awards_formatters.AwardFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.EmptyFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.EmptyFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.ItemsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ItemsBonusFormatter._getOverlayType (Runtime class dictionary)
- gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ItemsBonusFormatter._getHighlightType (Runtime class dictionary)
- gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ItemsBonusFormatter.getTooltip (Runtime class dictionary)
- gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ItemsBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ItemsBonusFormatter._getOverlayIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ItemsBonusFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ItemsBonusFormatter._getItems (Runtime class dictionary)
- gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ItemsBonusFormatter._getHighlightIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.ItemsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ItemsBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.server_events.awards_formatters.TokenBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._formatPMToken (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._formatResource (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._getTokenImages (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken (Runtime class dictionary)
- gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus (Runtime class dictionary)
- gui.server_events.awards_formatters.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.server_events.awards_formatters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.server_events.awards_formatters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.server_events.awards_formatters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.server_events.awards_formatters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.server_events.awards_formatters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CustomizationsBonusFormatter._getImage (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CustomizationsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CustomizationsBonusFormatter._makePostprocessTags (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CustomizationsBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CustomizationsBonusFormatter._getItemTypeName (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CustomizationsBonusFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CustomizationsBonusFormatter._createCustomizationBonus (Runtime class dictionary)
- gui.server_events.awards_formatters.CustomizationsBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CustomizationsBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.GoodiesBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.GoodiesEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesEpicBonusFormatter._getIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesEpicBonusFormatter._getDemountKitImages (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesEpicBonusFormatter._getLabelFormatter (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesEpicBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters._PreformattedBonus - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.itemTypeName (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_METHOD** -> gui.server_events.awards_formatters._PreformattedBonus._make (Runtime class dictionary)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.overlayIcon (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.specialArgs (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_METHOD** -> gui.server_events.awards_formatters._PreformattedBonus._asdict (Runtime class dictionary)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.tooltip (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.postProcessTags (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.highlightIcon (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.compensationReason (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.isWulfTooltip (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.areTokensPawned (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.label (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.bonusName (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.images (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_METHOD** -> gui.server_events.awards_formatters._PreformattedBonus._replace (Runtime class dictionary)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.isSpecial (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.userName (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.highlightType (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.isCompensation (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.align (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.specialAlias (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.overlayType (Runtime property descriptor)
- gui.server_events.awards_formatters._PreformattedBonus - **DECLARES_PROPERTY** -> gui.server_events.awards_formatters._PreformattedBonus.labelFormatter (Runtime property descriptor)
- gui.server_events.awards_formatters.CountableIntegralBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.CountableIntegralBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CountableIntegralBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.CountableIntegralBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CountableIntegralBonusFormatter._getLabelFormatter (Runtime class dictionary)
- gui.server_events.awards_formatters.CountableIntegralBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.CountableIntegralBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.VehiclesCompensationFormatter - **INHERITS** -> gui.server_events.awards_formatters.VehiclesBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.VehiclesCompensationFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.VehiclesCompensationFormatter._VehiclesCompensationFormatter__hasUniqueIcon (Runtime class dictionary)
- gui.server_events.awards_formatters.VehiclesCompensationFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.VehiclesCompensationFormatter._getLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.VehiclesCompensationFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.VehiclesCompensationFormatter._formatVehicle (Runtime class dictionary)
- gui.server_events.awards_formatters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.awards_formatters.BattlePassEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.BattlePassBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.BattlePassEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BattlePassEpicBonusFormatter._getLabelFormatter (Runtime class dictionary)
- gui.server_events.awards_formatters.BattlePassEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.BattlePassEpicBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.awards_formatters.QUESTS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.server_events.awards_formatters.QUESTS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.server_events.awards_formatters.QUESTS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.QUESTS.getBonusName (Runtime class dictionary)
- gui.server_events.awards_formatters.QUESTS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.QUESTS.getActionDescription (Runtime class dictionary)
- gui.server_events.awards_formatters.QUESTS - **DECLARES_METHOD** -> gui.server_events.awards_formatters.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesBonusFormatter._getImagesRecertificationForm (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesBonusFormatter._formatBonusLabel (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesBonusFormatter._getDemountKitImages (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesBonusFormatter._format (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesBonusFormatter._getMentoringLicenses (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesBonusFormatter._getUserName (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesBonusFormatter._getBoosters (Runtime class dictionary)
- gui.server_events.awards_formatters.GoodiesBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.GoodiesBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.ItemsEpicBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.ItemsBonusFormatter (Runtime class __bases__)
- gui.server_events.awards_formatters.ItemsEpicBonusFormatter - **DECLARES_METHOD** -> gui.server_events.awards_formatters.ItemsEpicBonusFormatter._getImages (Runtime class dictionary)
- gui.server_events.awards_formatters.COMPLETION_TOKENS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)