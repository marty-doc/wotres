# gui.battle_pass.battle_pass_bonuses_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_pass.battle_pass_bonuses_packers
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:22

## Objects

### gui.battle_pass.battle_pass_bonuses_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/battle_pass_bonuses_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BATTLE_PASS_Q_CHAIN_BONUS_NAME", 
    "BATTLE_PASS_RANDOM_QUEST_BONUS_NAME", 
    "BATTLE_PASS_SELECT_BONUS_NAME", 
    "BATTLE_PASS_STYLE_PROGRESS_BONUS_NAME", 
    "BaseBonusUIPacker", 
    "BattlePassBerthsBonusPacker", 
    "BattlePassBlueprintsBonusPacker", 
    "BattlePassCustomizationsBonusPacker", 
    "BattlePassDossierBonusPacker", 
    "BattlePassFreeXPPacker", 
    "BattlePassGoodiesBonusPacker", 
    "BattlePassLootBoxBonusPacker", 
    "BattlePassPremiumDaysPacker", 
    "BattlePassSlotsBonusPacker", 
    "BattlePassStyleProgressTokenBonusPacker", 
    "BattlePassTokenBonusPacker", 
    "BattlePassVehiclesBonusUIPacker", 
    "BlueprintBonusUIPacker", 
    "BlueprintsBonusSubtypes", 
    "BonusModel", 
    "BonusUIPacker", 
    "CREW_BONUS_X3_TOKEN", 
    "CoinBonusPacker", 
    "CreditsBonus", 
    "CrewBookBonusUIPacker", 
    "Currency", 
    "CurrencyBP", 
    "CustomizationTooltipContext", 
    "CustomizationsBonus", 
    "DossierBonusUIPacker", 
    "ExtendedCrewBookBonusUIPacker", 
    "ExtendedCurrenciesBonusUIPacker", 
    "ExtendedCurrencyBonusUIPacker", 
    "ExtendedItemBonusUIPacker", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "GoldBonus", 
    "GoodiesBonusUIPacker", 
    "IOffersDataProvider", 
    "ItemBonusUIPacker", 
    "ItemHighlightTypes", 
    "Money", 
    "QuestChainBonusPacker", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "RandomQuestBonusPacker", 
    "RewardItemModel", 
    "SelectBonusPacker", 
    "SimpleBonusUIPacker", 
    "TOOLTIPS_CONSTANTS", 
    "TYPE_CHECKING", 
    "TmanTemplateBonusPacker", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TooltipData", 
    "VehicleBonusModel", 
    "VehiclesBonus", 
    "VehiclesBonusUIPacker", 
    "_BattlePassFinalBonusPacker", 
    "_getCompensation", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "changeBonusTooltipData", 
    "contextmanager", 
    "copy", 
    "dependency", 
    "first", 
    "getBattlePassBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getOfferTokenByGift", 
    "getRecruitInfo", 
    "getSingleVehicleForCustomization", 
    "getStyleForChapter", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "packSpecialTooltipData", 
    "processAttachmentsSetTokens", 
    "useBigAwardInjection", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BATTLE_BONUS_X5_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_bonus_x5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BATTLE_PASS_Q_CHAIN_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePassQuestChainToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BATTLE_PASS_RANDOM_QUEST_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

randomQuestToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.BATTLE_PASS_SELECT_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePassSelectToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BATTLE_PASS_STYLE_PROGRESS_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

styleProgressToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BaseBonusUIPacker__collections", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packCommon", 
    "asyncGetToolTip", 
    "asyncPack", 
    "getContentId", 
    "getToolTip", 
    "isAsync", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassBlueprintsBonusPacker__ICON_NAME_PREFIX", 
    "_BattlePassBlueprintsBonusPacker__INTELLIGENCE_BLUEPRINT", 
    "_getBonusModel", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createBonusModel", 
    "_getContentId", 
    "_getLabel", 
    "_getToolTip", 
    "_getUserName", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._createBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, customizationItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, customizationItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_packIconBonusModel", 
    "_packSingleBoosterBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker._packIconBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, icon, count, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker._packSingleBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, booster, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker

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
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ICONS_AVAILABLE", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ICON_NAME_TEMPLATE", 
    "_STYLE_FIRST_LEVEL", 
    "_STYLE_MAX_LEVEL", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packSingleBonus", 
    "_rStyleProgression"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._rStyleProgression

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker"
}

**Additional Topics:** XML and Game Configuration, Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassTokenBonusPacker__packBattleBonusX5Token", 
    "_BattlePassTokenBonusPacker__packCrewBonusX3Token", 
    "_getTokenBonusPackers", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._BattlePassTokenBonusPacker__packBattleBonusX5Token

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._BattlePassTokenBonusPacker__packCrewBonusX3Token

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattlePassVehiclesBonusUIPacker__fillVehicle", 
    "_BattlePassVehiclesBonusUIPacker__packCompensationTooltip", 
    "_getContentId", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._BattlePassVehiclesBonusUIPacker__fillVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._BattlePassVehiclesBonusUIPacker__packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compensationBonus, vehicle, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIndex", 
    "getIsCompensation", 
    "getLabel", 
    "getName", 
    "getProbability", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getValue", 
    "setIndex", 
    "setIsCompensation", 
    "setLabel", 
    "setName", 
    "setProbability", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getIsCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setIsCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.CREW_BONUS_X3_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

crew_bonus_x3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "getTooltipIcon", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, book, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.Currency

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.CurrencyBP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BIT", 
    "TALER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.CurrencyBP._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CurrencyBP"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationTooltipContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationTooltipContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.showInventoryBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.showOnlyProgressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.skipQuestValidation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getC11nItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getWrappedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.hasAnyCustomCompensations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getAchievementTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getBadgeTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packSingleAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achievement, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getContentId", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker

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

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packIconBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, icon, count, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packMentorLicensesBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, form, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packSingleBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, booster, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, demountkit, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider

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

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._itemsSortFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ItemHighlightTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.ItemHighlightTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemHighlightTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "SIZE_ADAPTIVE", 
    "SIZE_BIG", 
    "SIZE_SMALL", 
    "_initialize", 
    "getBigIcon", 
    "getIcon", 
    "getId", 
    "getIsCollectionEntity", 
    "getItem", 
    "getItemType", 
    "getOverlayType", 
    "getType", 
    "getUserName", 
    "setBigIcon", 
    "setIcon", 
    "setId", 
    "setIsCollectionEntity", 
    "setItem", 
    "setItemType", 
    "setOverlayType", 
    "setType", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getIsCollectionEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setIsCollectionEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SelectBonusPacker__offersProvider", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus", 
    "getValue"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TmanTemplateBonusPacker__getBonusImageName", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIconBig", 
    "getIconSmall", 
    "getUserName", 
    "setIconBig", 
    "setIconSmall", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.getIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.getIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.setIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.setIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setIsElite", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model.RewardItemModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SPECIAL_ALIAS", 
    "_createUIName", 
    "_getCompensation", 
    "_getContentId", 
    "_getLabel", 
    "_getRentExpiryTime", 
    "_getToolTip", 
    "_pack", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicle", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._createUIName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, isRent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getRentExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rentDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassFinalBonusPacker__isBigImageUsed", 
    "_injectAwardID", 
    "setIsBigAward"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker._injectAwardID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker.setIsBigAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isBig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers._getCompensation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_pass.battle_pass_bonuses_packers.changeBonusTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusData, tooltipData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.contextmanager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_bonuses_packers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.getBattlePassBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.getOfferTokenByGift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_bonuses_packers.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.getSingleVehicleForCustomization

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customization)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_pass.battle_pass_bonuses_packers.getStyleForChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.packSpecialTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (specialReward, specialRewardItems, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.processAttachmentsSetTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses, showAttachmentsSets)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_pass.battle_pass_bonuses_packers.useBigAwardInjection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_bonuses_packers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.compensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._BattlePassVehiclesBonusUIPacker__fillVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._BattlePassVehiclesBonusUIPacker__packCompensationTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus - **INHERITS** -> gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.wrapToItemsPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getIconLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getTooltipIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.hasIconFormat (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemHighlightTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.ItemHighlightTypes - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._packToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._BattlePassTokenBonusPacker__packCrewBonusX3Token (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._BattlePassTokenBonusPacker__packBattleBonusX5Token (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CurrencyBP - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.CurrencyBP - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CurrencyBP._member_type_ (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker.setIsBigAward (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker._injectAwardID (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getTooltipId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setIndex (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setIsCompensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setTooltipContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getProbability (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getIndex (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setProbability (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getTooltipContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getIsCompensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setTooltipId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusModel._initialize (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model.RewardItemModel (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setIsElite (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setVehicleType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setVehicleLvl (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel._initialize (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getVehicleName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getIsElite (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getVehicleType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getVehicleLvl (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setVehicleName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._rStyleProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._isCollectionItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packMentorLicensesBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.getIconSmall (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.getIconBig (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.setUserName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.setIconSmall (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel._initialize (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.setIconBig (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.getUserName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._createBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getUserName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.stop (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.update (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.start (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.format (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.compensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.battle_pass_bonuses_packers - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setUserName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getOverlayType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setBigIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setOverlayType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getBigIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setIsCollectionEntity (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getIsCollectionEntity (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setItemType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel._initialize (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getItemType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getUserName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TooltipData._make (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.TooltipData.specialArgs (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TooltipData._asdict (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.TooltipData.isSpecial (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.TooltipData._replace (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.TooltipData.specialAlias (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.TooltipData.tooltip (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.GoodiesBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker._packIconBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker._packSingleBoosterBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.Currency - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Currency.currencyExternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Currency - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Currency.currencyInternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Currency - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Currency.convertExternal (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.Money.gold (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.getShortage (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.replace (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money._setValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.apply (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.Money.eventCoin (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.Money.equipCoin (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.iterallitems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.getNegative (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.toMoneyTuple (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.hasMoney (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.get (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.Money.bpcoin (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.replaceAll (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.iteritems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.copy (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.Money.crystal (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.getPositive (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.toAbs (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.getCurrency (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.isDefined (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.makeMoney (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.isCompound (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.extractMoneyDict (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money._Money__convert (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.isSet (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.Money.currencies (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.exchange (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.makeFrom (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.isCurrencyDefined (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money._copy (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.toNonNegative (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.toDictsList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.toSignDict (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.getSetCurrencies (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_bonuses_packers.Money.credits (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.items (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.toDict (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.Money.getSignValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker.pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoldBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.GoldBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.GoldBonus.getIconLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoldBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.GoldBonus.getIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoldBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.GoldBonus.getList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoldBonus - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.GoldBonus.hasIconFormat (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CrewBookBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BlueprintsBonusSubtypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)