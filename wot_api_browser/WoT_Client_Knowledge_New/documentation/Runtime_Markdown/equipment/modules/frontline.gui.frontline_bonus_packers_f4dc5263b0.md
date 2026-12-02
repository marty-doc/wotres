# frontline.gui.frontline_bonus_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.frontline_bonus_packers
- **Objects:** 94
- **Updated:** 2026-12-02 10:59:08

## Objects

### frontline.gui.frontline_bonus_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/frontline_bonus_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BattlePassPointsBonusPacker", 
    "BonusUIPacker", 
    "ClaimState", 
    "CrewBookBonusUIPacker", 
    "Currency", 
    "CustomizationBonusUIPacker", 
    "EPIC_SELECT_BONUS_NAME", 
    "EPIC_SKILL_TOKEN_NAME", 
    "FRONTLINE_BONUSES_ORDER", 
    "FrontlineAbilityTokenPacker", 
    "FrontlineBattlePassPointsBonusPacker", 
    "FrontlineCrewBookBonusPacker", 
    "FrontlineCrystalBonusPacker", 
    "FrontlineCustomizationBonusPacker", 
    "FrontlineGoodiesBonusPacker", 
    "FrontlineRewardModel", 
    "FrontlineSkillBonus", 
    "FrontlineTokenBonusPacker", 
    "GoodiesBonusUIPacker", 
    "SimpleBonusUIPacker", 
    "TooltipData", 
    "_keySortOrder", 
    "absolute_import", 
    "createTooltipData", 
    "getDefaultBonusPackersMap", 
    "getFrontlineBonusPacker", 
    "packBonusModelAndTooltipData", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getToolTip", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_bonus_packers.BonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.ClaimState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CLAIMABLE", 
    "STATIC", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.ClaimState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.ClaimState"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker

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

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, book, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.frontline_bonus_packers.Currency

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

### frontline.gui.frontline_bonus_packers.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### frontline.gui.frontline_bonus_packers.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.frontline_bonus_packers.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker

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

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### frontline.gui.frontline_bonus_packers.EPIC_SELECT_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

epicSelectToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.EPIC_SKILL_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

abilityToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker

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
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker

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
    "gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker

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
    "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, book, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_packSingleBonus", 
    "getToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker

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
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### frontline.gui.frontline_bonus_packers.FrontlineGoodiesBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packIconBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.frontline_bonus_packers.FrontlineGoodiesBonusPacker._packIconBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, icon, count, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineGoodiesBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getClaimState", 
    "getId", 
    "getOverlayType", 
    "getType", 
    "setClaimState", 
    "setId", 
    "setOverlayType", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getClaimState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setClaimState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_bonus_packers.FrontlineSkillBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker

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

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packIconBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, icon, count, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packMentorLicensesBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, form, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packSingleBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, booster, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, demountkit, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker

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

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.TooltipData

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

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers._keySortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.getFrontlineBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.frontline_bonus_packers.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

## Relationships

- frontline.gui.frontline_bonus_packers.FrontlineSkillBonus - **INHERITS** -> gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packMentorLicensesBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._getContentId (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._getContentId (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineGoodiesBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.GoodiesBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineGoodiesBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineGoodiesBonusPacker._packIconBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker._getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.ClaimState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.ClaimState - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.ClaimState._member_type_ (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CrewBookBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.TooltipData - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.TooltipData._make (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.TooltipData - **DECLARES_PROPERTY** -> frontline.gui.frontline_bonus_packers.TooltipData.specialArgs (Runtime property descriptor)
- frontline.gui.frontline_bonus_packers.TooltipData - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.TooltipData._asdict (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.TooltipData - **DECLARES_PROPERTY** -> frontline.gui.frontline_bonus_packers.TooltipData.isSpecial (Runtime property descriptor)
- frontline.gui.frontline_bonus_packers.TooltipData - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.TooltipData._replace (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.TooltipData - **DECLARES_PROPERTY** -> frontline.gui.frontline_bonus_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- frontline.gui.frontline_bonus_packers.TooltipData - **DECLARES_PROPERTY** -> frontline.gui.frontline_bonus_packers.TooltipData.specialAlias (Runtime property descriptor)
- frontline.gui.frontline_bonus_packers.TooltipData - **DECLARES_PROPERTY** -> frontline.gui.frontline_bonus_packers.TooltipData.tooltip (Runtime property descriptor)
- frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker._pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.Currency - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.Currency.currencyExternalName (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.Currency - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.Currency.currencyInternalName (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.Currency - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.Currency.convertExternal (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker._getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker.getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.frontline_bonus_packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getClaimState (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setClaimState (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineRewardModel._initialize (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getType (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getId (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setOverlayType (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setId (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getOverlayType (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel - **DECLARES_METHOD** -> frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setType (Runtime class dictionary)