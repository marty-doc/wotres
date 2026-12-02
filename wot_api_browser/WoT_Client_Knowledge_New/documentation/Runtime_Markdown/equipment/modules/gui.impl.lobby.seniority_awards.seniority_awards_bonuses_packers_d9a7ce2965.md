# gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers
- **Objects:** 92
- **Updated:** 2026-12-02 11:13:14

## Objects

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_bonuses_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BATTLE_BONUS_X5_TOKEN", 
    "BonusUIPacker", 
    "CurrenciesBonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "GUI_ITEM_TYPE", 
    "IconBonusModel", 
    "R", 
    "RewardItemModel", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TokensBonus", 
    "WDR_CURRENCY", 
    "_SeniorityAwardsCurrenciesBonusUIPacker", 
    "_SeniorityAwardsCustomizationBonusUIPacker", 
    "_SeniorityAwardsTokenBonusUIPacker", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "getDefaultBonusPackersMap", 
    "getSeniorityAwardsBonusPacker", 
    "makeTooltip"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BATTLE_BONUS_X5_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_bonus_x5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker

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

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker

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

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker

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

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.GUI_ITEM_TYPE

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

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.R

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

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getIsCollectionEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setIsCollectionEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel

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

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel.getIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel.getIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel.setIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel.setIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker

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

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus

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

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus._TOKEN_RECORD

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TOKEN_RECORD(id, expires, count, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.WDR_CURRENCY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wdrcoin

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsCurrenciesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsCurrenciesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsCurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsCustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsCustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_SeniorityAwardsTokenBonusUIPacker__packBattleBonusX5Token", 
    "_getTokenBonusPackers", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker._SeniorityAwardsTokenBonusUIPacker__packBattleBonusX5Token

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.getSeniorityAwardsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel.getIconSmall (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel.getIconBig (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel.setIconSmall (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel.setIconBig (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker._SeniorityAwardsTokenBonusUIPacker__packBattleBonusX5Token (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus.getTokens (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus.getCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokensBonus._TOKEN_RECORD (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.IconBonusModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getItem (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setItem (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setBigIcon (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setOverlayType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getBigIcon (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setIsCollectionEntity (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getIsCollectionEntity (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setItemType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getItemType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getId (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setId (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.RewardItemModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsCustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsCustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker._packCommon (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.CurrenciesBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsCurrenciesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsCurrenciesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers._SeniorityAwardsCurrenciesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers.BonusUIPacker.pack (Runtime class dictionary)