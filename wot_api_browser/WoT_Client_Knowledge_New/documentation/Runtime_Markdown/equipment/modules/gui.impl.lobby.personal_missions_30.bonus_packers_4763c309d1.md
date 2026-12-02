# gui.impl.lobby.personal_missions_30.bonus_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.personal_missions_30.bonus_packers
- **Objects:** 350
- **Updated:** 2026-12-02 11:12:52

## Objects

### gui.impl.lobby.personal_missions_30.bonus_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/personal_missions_30/bonus_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 79, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BaseBonusUIPacker", 
    "BlueprintBonusUIPacker", 
    "BlueprintsBonusSubtypes", 
    "BonusUIPacker", 
    "CREW_BOOK_RARITY", 
    "CrewBookBonusUIPacker", 
    "CrewBooksBonus", 
    "Currency", 
    "CustomizationBonusUIPacker", 
    "CustomizationTooltipContext", 
    "CustomizationsBonus", 
    "DOSSIER_BADGE_ICON_PREFIX", 
    "DOSSIER_BADGE_POSTFIX", 
    "DossierBonusUIPacker", 
    "GUI_ITEM_TYPE", 
    "GoodiesBonusUIPacker", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "IconBonusModel", 
    "ItemBonusUIPacker", 
    "ItemsBonus", 
    "LAST_ORDER", 
    "PM3BlueprintBonusUIPacker", 
    "PM3CrewBookBonusUIPacker", 
    "PM3CustomizationBonusUIPacker", 
    "PM3DashboardCustomizationBonusUIPacker", 
    "PM3DossierBonusUIPacker", 
    "PM3GoodiesBonusUIPacker", 
    "PM3ItemBonusUIPacker", 
    "PM3PremiumPacker", 
    "PM3TmanTemplateBonusPacker", 
    "PM3TokenBonusUIPacker", 
    "PM_BRANCH", 
    "PM_BRANCH_TO_FREE_TOKEN_NAME", 
    "PM_POINTS_TOKEN", 
    "PREMIUM_ENTITLEMENTS", 
    "PawnedBonusPacker", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "REWARDS_ORDER", 
    "Rarity", 
    "SimpleBonus", 
    "SimpleBonusUIPacker", 
    "StyleBonusModel", 
    "TOOLTIPS_CONSTANTS", 
    "TmanTemplateTokensBonus", 
    "TokenBonusUIPacker", 
    "TokensBonus", 
    "TooltipData", 
    "UmgRewardModel", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getItemTypeID", 
    "getLocalizedBonusName", 
    "getNotificationBonusOrder", 
    "getRecruitInfo", 
    "getRewardOrder", 
    "getSingleVehicleForCustomization", 
    "isPMPoints", 
    "logging", 
    "missions_helper", 
    "packMissionsBonusModelAndTooltipData", 
    "parseComplexToken", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.AWARDS_SIZES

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.BATTLE_BONUS_X5_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_bonus_x5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CREW_BOOK_RARITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, book, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CrewBooksBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getItems", 
    "getLightViewModelData", 
    "getWrappedLootBoxesBonusList", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Crew and Skills, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.Currency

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

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.Currency"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.Currency"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext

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

**Additional Topics:** Missions and Objectives, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationTooltipContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationTooltipContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.showInventoryBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.showOnlyProgressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.skipQuestValidation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CustomizationsBonus__getCommonAwardsVOs", 
    "_CustomizationsBonus__getItemTypeStr", 
    "_CustomizationsBonus__itemTooltip", 
    "_getWrappedBonusList", 
    "c11n", 
    "compensation", 
    "getC11nItem", 
    "getCustomizations", 
    "getList", 
    "getWrappedBonus", 
    "hasAnyCustomCompensations", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getC11nItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getWrappedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.hasAnyCustomCompensations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.DOSSIER_BADGE_ICON_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

badge_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.DOSSIER_BADGE_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_badge

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getAchievementTooltip", 
    "_getBadgeTooltip", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packAchievements", 
    "_packBadges", 
    "_packSingleAchievement", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getAchievementTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getBadgeTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packSingleAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achievement, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packIconBonusModel", 
    "_packMentorLicensesBonus", 
    "_packRecertificationFormsBonus", 
    "_packSingleBoosterBonus", 
    "_packSingleDemountKitBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packIconBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, icon, count, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packMentorLicensesBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, form, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packSingleBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, booster, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, demountkit, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService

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

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Missions and Objectives, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_itemsSortFunction", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._itemsSortFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.makeItemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.LAST_ORDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

40

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_blueprintsChecker", 
    "_getNationalLabel", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker._blueprintsChecker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker._getNationalLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PM3CrewBookBonusUIPacker__itemsCache", 
    "_crewBooksChecker", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker._crewBooksChecker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, book)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3CustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_PM3DashboardCustomizationBonusUIPacker__c11n", 
    "_customizationsChecker", 
    "_getBonusModel", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._customizationsChecker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_dossierChecker", 
    "_packAchievements", 
    "_packBadges"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker._dossierChecker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker._packAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker._packBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3GoodiesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3GoodiesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_itemsChecker", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker._itemsChecker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3PremiumPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_PM3PremiumPacker__PREMIUM_YEAR", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3PremiumPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3PremiumPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PM3TmanTemplateBonusPacker__packTmanTemplateToken", 
    "_getContentId", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._PM3TmanTemplateBonusPacker__packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PM3TokenBonusUIPacker__isOperationCompleted", 
    "_pack", 
    "_tokensChecker", 
    "setIsOperationCompleted"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker._tokensChecker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker.setIsOperationCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isOperationCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PM_POINTS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PREMIUM_ENTITLEMENTS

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

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.bonus_packers.PawnedBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_pack", 
    "eventsCache"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.PawnedBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PawnedBonusPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.bonus_packers.Rarity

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_SimpleBonus__getCommonAwardsVOs", 
    "_format", 
    "_getWrappedBonusList", 
    "carouselFormat", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getCompensationReason", 
    "getContext", 
    "getDescription", 
    "getIcon", 
    "getIconBySize", 
    "getIconLabel", 
    "getIconResource", 
    "getLightViewModelData", 
    "getList", 
    "getName", 
    "getTooltip", 
    "getTooltipData", 
    "getTooltipIcon", 
    "getValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "hasIconFormat", 
    "isCompensation", 
    "isEqual", 
    "isShowInGUI", 
    "itemsCache", 
    "setValue", 
    "updateContext", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.carouselFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getCompensationReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIconResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getWrappedEpicBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.isCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.updateContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STYLE_3D_REWARD_NAME", 
    "_initialize", 
    "getId", 
    "setId"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TOOLTIPS_CONSTANTS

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_BATTLE_BONUS_X5_TOKEN_SOURCE", 
    "_CREW_BONUS_X3_TOKEN_SOURCE", 
    "_GOLD_MISSION_TOKEN_SOURCE", 
    "_PM_POINTS_TOKEN_SOURCE", 
    "_RANKED_TOKEN_SOURCE", 
    "_TokenBonusUIPacker__getBonusFactorTooltip", 
    "_TokenBonusUIPacker__getComplexToolTip", 
    "_TokenBonusUIPacker__getExchangeRateTooltip", 
    "_TokenBonusUIPacker__getGoldMissionTooltip", 
    "_TokenBonusUIPacker__getPMPointsTooltip", 
    "_TokenBonusUIPacker__getRankedPointToolTip", 
    "_TokenBonusUIPacker__packBonusQuestToken", 
    "_TokenBonusUIPacker__packComplexToken", 
    "_TokenBonusUIPacker__packExchangeRateToken", 
    "_TokenBonusUIPacker__packGoldMissionToken", 
    "_TokenBonusUIPacker__packRankedToken", 
    "_eventsCache", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getToolTip", 
    "_getTooltipsPackers", 
    "_isTokenForTooltipValid", 
    "_pack", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus._TOKEN_RECORD

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TOKEN_RECORD(id, expires, count, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsLocked", 
    "setIsLocked"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel.getIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel.setIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.getBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isRewardScreen=False, isOperationCompleted=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.getItemTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.getLocalizedBonusName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.getNotificationBonusOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.personal_missions_30.bonus_packers.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.getRewardOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.bonus_packers.isPMPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.packMissionsBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.parseComplexToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.bonus_packers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

## Relationships

- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.compensation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker._dossierChecker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker._packBadges (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3CustomizationBonusUIPacker - **INHERITS** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.getTokens (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.getCount (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus._TOKEN_RECORD (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.getItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.format (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.getLightViewModelData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.updateContext (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus._format (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.setValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.format (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getCompensationReason (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getContext (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIconResource (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.isCompensation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.carouselFormat (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.isEqual (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIconBySize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3GoodiesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.GoodiesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3GoodiesBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel.setIsLocked (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel.getIsLocked (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._customizationsChecker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3PremiumPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3PremiumPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3PremiumPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PawnedBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PawnedBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PawnedBonusPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CrewBookBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker._crewBooksChecker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker._blueprintsChecker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker._getNationalLabel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker._tokensChecker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker.setIsOperationCompleted (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packMentorLicensesBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker._itemsChecker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.bonus_packers.Rarity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.format (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.getList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.getItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._PM3TmanTemplateBonusPacker__packTmanTemplateToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.Currency - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.Currency - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.Currency - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel.setId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel.getId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintsBonusSubtypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)