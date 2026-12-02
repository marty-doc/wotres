# gui.impl.lobby.battle_matters.battle_matters_bonus_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_matters.battle_matters_bonus_packer
- **Objects:** 203
- **Updated:** 2026-12-02 11:10:32

## Objects

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "BaseBonusUIPacker", 
    "BattleMattersBlueprintBonusUIPacker", 
    "BattleMattersDossierBonusUIPacker", 
    "BattleMattersEntitlementsBonusUIPacker", 
    "BattleMattersMainViewModel", 
    "BattleMattersTokenBonusUIPacker", 
    "BattleMattersVehicleModel", 
    "BattleMattersVehiclesBonusUIPacker", 
    "BlueprintBonusTypes", 
    "BlueprintBonusUIPacker", 
    "BlueprintsBonusSubtypes", 
    "BonusUIPacker", 
    "Currency", 
    "DossierBonusUIPacker", 
    "ExtendedItemBonusUIPacker", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IBattleMattersController", 
    "IconBonusModel", 
    "NONE_INDEX", 
    "PREMIUM_ENTITLEMENTS", 
    "R", 
    "SELECTABLE_BONUS_NAME", 
    "SLOT_HIGHLIGHT_TYPES", 
    "SelectableBonusPacker", 
    "TOOLTIPS_CONSTANTS", 
    "VehiclesBonus", 
    "VehiclesBonusUIPacker", 
    "_CUSTOMIZATIONS_ORDER", 
    "_CUSTOM_SORT_KEY", 
    "_DEVICES_TYPES_ORDER", 
    "_ITEMS_TYPES_ORDER", 
    "_REWARDS_ORDER", 
    "_blueprintsNationSortKey", 
    "_customizationsSortKey", 
    "_itemsSortKey", 
    "_logger", 
    "_vehiclesSortKey", 
    "absolute_import", 
    "backport", 
    "battleMattersSortKey", 
    "blueprintsSortKey", 
    "bonusesSortKey", 
    "dependency", 
    "first", 
    "getBattleMattersBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getIconResourceName", 
    "getNationLessName", 
    "indexesSortKey", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ACHIEVEMENT_BLOCK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNationalLbl", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker._getNationalLbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersDossierBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_ITEMS_TO_SKIP", 
    "_packAchievements"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersDossierBonusUIPacker._packAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersDossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersEntitlementsBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_ITEMS_TO_SKIP", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersEntitlementsBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersEntitlementsBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ARG_QUEST_ID", 
    "NAME_TOKEN_REWARD", 
    "NAME_VEHICLE_REWARD", 
    "_initialize", 
    "getIsRewardsViewOpen", 
    "getQuestProgressType", 
    "getQuests", 
    "getQuestsType", 
    "onClose", 
    "onSelectDelayedReward", 
    "onShowAnimForQuest", 
    "onShowMainReward", 
    "onShowManual", 
    "onShowManualForQuest", 
    "onShowView", 
    "questProgress", 
    "setIsRewardsViewOpen", 
    "setQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getIsRewardsViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getQuestProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.questProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.setIsRewardsViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.setQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattleMattersTokenBonusUIPacker__battleMattersController", 
    "_BattleMattersTokenBonusUIPacker__isVehicleReceived", 
    "_getToolTip", 
    "_getTooltipSpecialAlias", 
    "_makeRewardItemModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.selectable_reward.bonus_packers.SelectableBonusPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._BattleMattersTokenBonusUIPacker__isVehicleReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._getTooltipSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._makeRewardItemModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "getIndex", 
    "getIsElite", 
    "getIsInHangar", 
    "getLevel", 
    "getNation", 
    "getRentLength", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getUserName", 
    "getVehCD", 
    "getVehName", 
    "getVehType", 
    "setIndex", 
    "setIsElite", 
    "setIsInHangar", 
    "setLevel", 
    "setNation", 
    "setRentLength", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setUserName", 
    "setVehCD", 
    "setVehName", 
    "setVehType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getIsInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getRentLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getVehCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getVehName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setIsInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setRentLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setVehCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setVehName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packVehicleBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BLUEPRINTS", 
    "BLUEPRINTS_ANY", 
    "FINAL_BLUEPRINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintsBonusSubtypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FINAL_FRAGMENT", 
    "NATION_FRAGMENT", 
    "RANDOM_FRAGMENT", 
    "RANDOM_NATIONAL_FRAGMENT", 
    "UNIVERSAL_FRAGMENT", 
    "USE_CONGRATS", 
    "VEHICLE_FRAGMENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getAchievementTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getBadgeTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packSingleAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achievement, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.GUI_ITEM_TYPE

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.NONE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.PREMIUM_ENTITLEMENTS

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

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.R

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SELECTABLE_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

selectableBonus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SLOT_HIGHLIGHT_TYPES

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SelectableBonusPacker__getBonusOffer", 
    "_SelectableBonusPacker__offersProvider", 
    "_getContentId", 
    "_getToolTip", 
    "_getTooltipSpecialAlias", 
    "_makeRewardItemModel", 
    "_pack", 
    "_packSingleBonus", 
    "getValue"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._SelectableBonusPacker__getBonusOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._getTooltipSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._makeRewardItemModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.TOOLTIPS_CONSTANTS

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._createUIName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, isRent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getRentExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rentDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer._blueprintsNationSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer._customizationsSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer._itemsSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer._logger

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer._vehiclesSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.battleMattersSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.blueprintsSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.bonusesSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.getBattleMattersBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.getIconResourceName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.getNationLessName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.indexesSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sequence, bonusName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SLOT_HIGHLIGHT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersDossierBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.DossierBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersDossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersDossierBonusUIPacker._packAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getIndex (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setIndex (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getTooltipId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setVehType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setIsInHangar (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getNation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getIsInHangar (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setVehName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setTooltipContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getVehCD (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setTooltipId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getRentLength (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setRentLength (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getVehName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getVehType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getTooltipContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setVehCD (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setNation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._makeRewardItemModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._SelectableBonusPacker__getBonusOffer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker._getNationalLbl (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker - **INHERITS** -> gui.selectable_reward.bonus_packers.SelectableBonusPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._makeRewardItemModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._BattleMattersTokenBonusUIPacker__isVehicleReceived (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getQuestsType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getQuestProgressType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.questProgress (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.setIsRewardsViewOpen (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.setQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getIsRewardsViewOpen (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.format (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.compensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersEntitlementsBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersEntitlementsBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersEntitlementsBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintsBonusSubtypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)