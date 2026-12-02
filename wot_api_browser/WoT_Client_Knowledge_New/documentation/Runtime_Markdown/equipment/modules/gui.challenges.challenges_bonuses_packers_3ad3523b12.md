# gui.challenges.challenges_bonuses_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.challenges.challenges_bonuses_packers
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:45

## Objects

### gui.challenges.challenges_bonuses_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/challenges/challenges_bonuses_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AttachmentsSetTokenBonus", 
    "AttachmentsSetTokenBonusPacker", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BaseBonusUIPacker", 
    "BlueprintBonusUIPacker", 
    "BlueprintsBonusSubtypes", 
    "BonusModel", 
    "BonusUIPacker", 
    "CREW_BONUS_X3_TOKEN", 
    "ChallengeMainRewardTypes", 
    "ChallengesAttachmentsSetTokenBonusPacker", 
    "ChallengesBPCoinBonusUIPacker", 
    "ChallengesBlueprintBonusUIPacker", 
    "ChallengesCrewBookBonusUIPacker", 
    "ChallengesCrewSkinBonusUIPacker", 
    "ChallengesCurrenciesBonusUIPacker", 
    "ChallengesCurrencyBonusUIPacker", 
    "ChallengesCustomizationsBonusUIPacker", 
    "ChallengesGoodiesBonusUIPacker", 
    "ChallengesItemBonusUIPacker", 
    "ChallengesLootBoxBonusUIPacker", 
    "ChallengesPostBattleLootBoxBonusUIPacker", 
    "ChallengesPostBattlePremiumBonusUIPacker", 
    "ChallengesPostBattleTmanTemplateBonusUIPacker", 
    "ChallengesPremiumBonusUIPacker", 
    "ChallengesSlotsBonusUIPacker", 
    "ChallengesTmanTemplateBonusUIPacker", 
    "ChallengesTokenBonusUIPacker", 
    "ChallengesVehiclesBonusUIPacker", 
    "CrewBookBonusUIPacker", 
    "CrewSkinBonusUIPacker", 
    "CurrenciesBonusUIPacker", 
    "Currency", 
    "CurrencyBP", 
    "Customization3Dand2DbonusUIPacker", 
    "CustomizationTooltipContext", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "GoodiesBonusUIPacker", 
    "ICustomizationService", 
    "ItemBonusUIPacker", 
    "Money", 
    "PREMIUM_ENTITLEMENTS", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "SimpleBonusUIPacker", 
    "SkillModel", 
    "TOOLTIPS_CONSTANTS", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TooltipData", 
    "VEH_COMP_R_ID", 
    "VehicleType", 
    "VehiclesBonus", 
    "VehiclesBonusUIPacker", 
    "_BONUSES", 
    "_getVehicleUIData", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "copy", 
    "dependency", 
    "first", 
    "getChallengesBonusPacker", 
    "getChallengesPostBattleBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getIconResourceName", 
    "getLocalizedBonusName", 
    "getRecruitInfo", 
    "getSingleVehicleForCustomization", 
    "getUnicName", 
    "int2roman", 
    "logging", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.AWARDS_SIZES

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

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ATTACHMENTS_SET_NAME_RES", 
    "_ATTACHMENTS_SET_TOOLTIP_RES", 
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

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._ATTACHMENTS_SET_NAME_RES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._ATTACHMENTS_SET_TOOLTIP_RES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.BATTLE_BONUS_X5_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_bonus_x5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface

### gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker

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

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_initialize", 
    "getBonusType", 
    "getCount", 
    "getDescription", 
    "getId", 
    "getIsElite", 
    "getIsInHangar", 
    "getIsRent", 
    "getLevel", 
    "getOverlayType", 
    "getSkills", 
    "getSkillsType", 
    "getStyleID", 
    "getType", 
    "getVehicleShortName", 
    "setBonusType", 
    "setCount", 
    "setDescription", 
    "setId", 
    "setIsElite", 
    "setIsInHangar", 
    "setIsRent", 
    "setLevel", 
    "setOverlayType", 
    "setSkills", 
    "setStyleID", 
    "setType", 
    "setVehicleShortName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getIsInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.BonusModel.getIsRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getSkillsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.getVehicleShortName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.BonusModel.setBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.setCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.setIsInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.BonusModel.setIsRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.setSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.setStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.BonusModel.setVehicleShortName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.CREW_BONUS_X3_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

crew_bonus_x3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengeMainRewardTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ATTACHMENTS_SET", 
    "CREDITS", 
    "CREW_MEMBER", 
    "CRYSTAL", 
    "EMPTY", 
    "EQUIP_COIN", 
    "FREE_XP", 
    "GOLD", 
    "IMPROVED_EQUIPMENT", 
    "STYLE_2D", 
    "STYLE_3D", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.challenges.challenges_bonuses_packers.ChallengeMainRewardTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengeMainRewardTypes"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker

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
    "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
  ]
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getContentId", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_pack", 
    "getTooltip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesCrewBookBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesCrewBookBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, book, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesCrewSkinBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesCrewSkinBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, crewSkin, count, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getContentId", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker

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

**Additional Topics:** User Interface, Progression and Economy

### gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ChallengesCustomizationsBonusUIPacker__getCompensation", 
    "_ChallengesCustomizationsBonusUIPacker__isLockedStyle", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._ChallengesCustomizationsBonusUIPacker__getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._ChallengesCustomizationsBonusUIPacker__isLockedStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker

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

**Additional Topics:** User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker._packIconBonusModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker._packSingleBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, booster, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_ChallengesItemBonusUIPacker__getDescription", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker._ChallengesItemBonusUIPacker__getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker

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

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker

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
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker"
}

**Additional Topics:** Battle Logic, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker"
}

**Additional Topics:** Battle Logic, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker"
}

**Additional Topics:** Battle Logic, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker"
}

**Additional Topics:** Battle Logic, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattlePremiumBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_ICONS_AVAILABLE", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattlePremiumBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPostBattlePremiumBonusUIPacker"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleTmanTemplateBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleTmanTemplateBonusUIPacker._packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPostBattleTmanTemplateBonusUIPacker"
}

**Additional Topics:** Battle Logic, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker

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
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ChallengesTmanTemplateBonusUIPacker__getBonusImageName", 
    "_ChallengesTmanTemplateBonusUIPacker__packTmanSkills", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._ChallengesTmanTemplateBonusUIPacker__getBonusImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ChallengesTokenBonusUIPacker__packBattleBonusX5Token", 
    "_ChallengesTokenBonusUIPacker__packCrewBonusX3Token", 
    "_getTokenBonusPackers", 
    "_getTooltipsPackers", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._ChallengesTokenBonusUIPacker__packBattleBonusX5Token

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker"
}

**Additional Topics:** Battle Logic, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._ChallengesTokenBonusUIPacker__packCrewBonusX3Token

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ChallengesVehiclesBonusUIPacker__customizationService", 
    "_ChallengesVehiclesBonusUIPacker__fillVehicleInfo", 
    "_ChallengesVehiclesBonusUIPacker__getCompensation", 
    "_getContentId", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._ChallengesVehiclesBonusUIPacker__fillVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker"
}

**Additional Topics:** Vehicles, User Interface

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._ChallengesVehiclesBonusUIPacker__getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compensationBonus, vehicle, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker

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

### gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, book, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker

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
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, crewSkin, count, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_pack", 
    "_packCommon", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.CurrencyBP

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

**Additional Topics:** User Interface, Progression and Economy

### gui.challenges.challenges_bonuses_packers.CurrencyBP._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CurrencyBP"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.challenges.challenges_bonuses_packers.Customization3Dand2DbonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_3D_STYLE_ICON_NAME", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.Customization3Dand2DbonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Customization3Dand2DbonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext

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

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationTooltipContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationTooltipContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.showInventoryBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.showOnlyProgressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.skipQuestValidation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.challenges.challenges_bonuses_packers.GUI_ITEM_TYPE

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

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker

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

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packIconBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, icon, count, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packMentorLicensesBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, form, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packSingleBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, booster, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, demountkit, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.challenges.challenges_bonuses_packers.ICustomizationService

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

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.challenges.challenges_bonuses_packers.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.challenges.challenges_bonuses_packers.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.challenges.challenges_bonuses_packers.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### gui.challenges.challenges_bonuses_packers.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### gui.challenges.challenges_bonuses_packers.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.challenges.challenges_bonuses_packers.Money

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

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.challenges.challenges_bonuses_packers.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.challenges.challenges_bonuses_packers.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.challenges.challenges_bonuses_packers.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.challenges.challenges_bonuses_packers.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.PREMIUM_ENTITLEMENTS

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

### gui.challenges.challenges_bonuses_packers.R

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

### gui.challenges.challenges_bonuses_packers.RECRUIT_TMAN_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tman_template

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker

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

### gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.SkillModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsZero", 
    "getName", 
    "setIsZero", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.SkillModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.SkillModel.getIsZero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.SkillModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.SkillModel.setIsZero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.SkillModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### gui.challenges.challenges_bonuses_packers.TOOLTIPS_CONSTANTS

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

### gui.challenges.challenges_bonuses_packers.TokenBonusModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusModel.getIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusModel.getIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusModel.setIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusModel.setIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker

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

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TooltipData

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

### gui.challenges.challenges_bonuses_packers.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.VehicleType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ATSPG", 
    "HEAVY", 
    "LIGHT", 
    "MEDIUM", 
    "SPG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehicleType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehicleType"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus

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

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker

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

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._createUIName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, isRent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getRentExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rentDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers._getVehicleUIData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.challenges.challenges_bonuses_packers._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.challenges.challenges_bonuses_packers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.getChallengesPostBattleBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.challenges.challenges_bonuses_packers.getIconResourceName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.challenges.challenges_bonuses_packers.getLocalizedBonusName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.getUnicName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.challenges.challenges_bonuses_packers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker._getBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengeMainRewardTypes - **INHERITS** -> challenges_common._Enum (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengeMainRewardTypes - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengeMainRewardTypes._member_type_ (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattlePremiumBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattlePremiumBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesPostBattlePremiumBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker.getTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CurrencyBP - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.CurrencyBP - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CurrencyBP._member_type_ (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._ChallengesVehiclesBonusUIPacker__fillVehicleInfo (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._ChallengesVehiclesBonusUIPacker__getCompensation (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setIsRent (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getStyleID (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setSkills (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getOverlayType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getDescription (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setCount (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setVehicleShortName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setIsInHangar (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getIsInHangar (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setOverlayType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getCount (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setStyleID (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getSkills (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getVehicleShortName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setDescription (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel._initialize (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getLevel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getSkillsType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getBonusType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getIsElite (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setBonusType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setIsElite (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.getIsRent (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusModel.setLevel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._ChallengesTokenBonusUIPacker__packBattleBonusX5Token (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._ChallengesTokenBonusUIPacker__packCrewBonusX3Token (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.Money.gold (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.getShortage (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.replace (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money._setValue (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.apply (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.Money.eventCoin (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.Money.equipCoin (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.iterallitems (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.getNegative (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.toMoneyTuple (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.hasMoney (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.get (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.Money.bpcoin (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.replaceAll (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.iteritems (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.copy (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.Money.crystal (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.getPositive (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.toAbs (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.getCurrency (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.isDefined (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.makeMoney (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.isCompound (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.extractMoneyDict (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money._Money__convert (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.isSet (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.Money.currencies (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.exchange (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.makeFrom (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.isCurrencyDefined (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money._copy (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.toNonNegative (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.toDictsList (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.toSignDict (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.getSetCurrencies (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.Money.credits (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.items (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.toDict (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Money.getSignValue (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SkillModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.SkillModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.SkillModel.setName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SkillModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.SkillModel.getName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SkillModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.SkillModel.setIsZero (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SkillModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.SkillModel.getIsZero (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SkillModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.SkillModel._initialize (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker._packCommon (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.fini (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.init (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getItems (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCrewBookBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CrewBookBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesCrewBookBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesCrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packMentorLicensesBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehicleType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.VehicleType - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehicleType._member_type_ (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusModel.getIconSmall (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusModel.getIconBig (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusModel.setUserName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusModel.setIconSmall (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusModel._initialize (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusModel.setIconBig (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TokenBonusModel.getUserName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.challenges.challenges_bonuses_packers.Customization3Dand2DbonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.Customization3Dand2DbonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Customization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.format (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.compensation (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._ATTACHMENTS_SET_TOOLTIP_RES (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._getBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._ATTACHMENTS_SET_NAME_RES (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._ChallengesCustomizationsBonusUIPacker__getCompensation (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._ChallengesCustomizationsBonusUIPacker__isLockedStyle (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.challenges.challenges_bonuses_packers.ChallengesCrewSkinBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesCrewSkinBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesCrewSkinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.GoodiesBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleTmanTemplateBonusUIPacker - **INHERITS** -> gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleTmanTemplateBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesPostBattleTmanTemplateBonusUIPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker._ChallengesItemBonusUIPacker__getDescription (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.TooltipData - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TooltipData._make (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TooltipData - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.TooltipData.specialArgs (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.TooltipData - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TooltipData._asdict (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TooltipData - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.TooltipData.isSpecial (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.TooltipData - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.TooltipData._replace (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TooltipData - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.TooltipData - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.TooltipData.specialAlias (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.TooltipData - **DECLARES_PROPERTY** -> gui.challenges.challenges_bonuses_packers.TooltipData.tooltip (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._ChallengesTmanTemplateBonusUIPacker__getBonusImageName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._ChallengesTmanTemplateBonusUIPacker__packTmanSkills (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.Currency - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Currency.currencyExternalName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Currency - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Currency.currencyInternalName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Currency - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.Currency.convertExternal (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.BonusUIPacker.pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonus - **DECLARES_METHOD** -> gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonus.isShowInGUI (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BlueprintsBonusSubtypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)