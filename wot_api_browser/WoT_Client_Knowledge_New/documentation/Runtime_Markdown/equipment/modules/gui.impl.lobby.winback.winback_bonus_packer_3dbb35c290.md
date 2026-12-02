# gui.impl.lobby.winback.winback_bonus_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.winback.winback_bonus_packer
- **Objects:** 263
- **Updated:** 2026-12-02 11:14:12

## Objects

### gui.impl.lobby.winback.winback_bonus_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/winback/winback_bonus_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 63, 
  "attribute_names": [
    "BaseBonusUIPacker", 
    "BattleMattersBlueprintBonusUIPacker", 
    "BlueprintBonusTypes", 
    "BlueprintBonusUIPacker", 
    "BlueprintTypes", 
    "BonusUIPacker", 
    "DiscountVehicleBonusModel", 
    "GOODIE_VARIETY", 
    "GoodiesBonus", 
    "IGoodiesCache", 
    "IItemsCache", 
    "IWinbackController", 
    "NationalBlueprintOfferBonus", 
    "OrderedDict", 
    "R", 
    "RentType", 
    "RentVehicleBonusModel", 
    "RewardName", 
    "TokensBonus", 
    "VehicleBonusModel", 
    "VehicleSelectableBonusModel", 
    "VehiclesBonus", 
    "WINBACK_DISCOUNTS", 
    "WinbackBlueprintBonusModel", 
    "WinbackBlueprintUIPacker", 
    "WinbackDiscountBonusUIPacker", 
    "WinbackSelectableBonus", 
    "WinbackVehicleBonus", 
    "WinbackVehicleDiscountBonus", 
    "WinbackVehiclesBonusUIPacker", 
    "_BONUS_COUNT", 
    "_RENT_MAP", 
    "_getCount", 
    "_logger", 
    "cutVehDiscountsFromBonuses", 
    "cutVehicles", 
    "cutWinbackBonuses", 
    "cutWinbackTokens", 
    "deepcopy", 
    "defaultdict", 
    "dependency", 
    "getDefaultBonusPackersMap", 
    "getDiscountFromBlueprint", 
    "getDiscountFromGoody", 
    "getFragmentType", 
    "getNationLessName", 
    "getNonQuestBonuses", 
    "getWinbackBonusPacker", 
    "getWinbackBonuses", 
    "getWinbackMapping", 
    "handleVehicleBonuses", 
    "handleWinbackBonusesData", 
    "handleWinbackDiscounts", 
    "handleWinbackOfferTokens", 
    "logging", 
    "packWinbackBonusModelAndTooltipData", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker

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

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker._getNationalLbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusTypes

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

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker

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

### gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BlueprintTypes

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker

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

### gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getIsSelected", 
    "getNewExp", 
    "getNewPrice", 
    "getOldExp", 
    "getOldPrice", 
    "setIsSelected", 
    "setNewExp", 
    "setNewPrice", 
    "setOldExp", 
    "setOldPrice"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.winback.vehicle_bonus_model.VehicleBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getNewExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getNewPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getOldExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getOldPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setNewExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setNewPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setOldExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setOldPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.GOODIE_VARIETY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "GOODIES", 
    "_GoodiesBonus__getCommonAwardsVOs", 
    "_GoodiesBonus__itemTooltip", 
    "_GoodiesBonus__makeBoosterVO", 
    "_getGoodies", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getBoosters", 
    "getDemountKits", 
    "getDiscounts", 
    "getList", 
    "getMentoringLicenses", 
    "getRecertificationForms", 
    "getWrappedLootBoxesBonusList", 
    "goodiesCache", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._GoodiesBonus__itemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (booster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._GoodiesBonus__makeBoosterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (booster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._getGoodies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache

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

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache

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

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "displayedBonusData", 
    "getGiftCount", 
    "getInventoryCount", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.NationalBlueprintBonus"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.displayedBonusData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getInventoryCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getOfferIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.R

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

### gui.impl.lobby.winback.winback_bonus_packer.RentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLES", 
    "TIME", 
    "WINS", 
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

### gui.impl.lobby.winback.winback_bonus_packer.RentType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.RentType"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getRentDuration", 
    "getRentType", 
    "setRentDuration", 
    "setRentType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.winback.vehicle_bonus_model.VehicleBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.getRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.getRentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.setRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.setRentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.RewardName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "SELECTABLE_VEHICLE_DISCOUNT", 
    "SELECTABLE_VEHICLE_FOR_GIFT", 
    "VEHICLE_DISCOUNT", 
    "VEHICLE_FOR_GIFT", 
    "VEHICLE_FOR_RENT", 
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

### gui.impl.lobby.winback.winback_bonus_packer.RewardName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.RewardName"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.winback.winback_bonus_packer.TokensBonus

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

### gui.impl.lobby.winback.winback_bonus_packer.TokensBonus._TOKEN_RECORD

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TOKEN_RECORD(id, expires, count, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.TokensBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.TokensBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.TokensBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.TokensBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.TokensBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getExpDiscount", 
    "getIsElite", 
    "getIsFromStorage", 
    "getNation", 
    "getPriceDiscount", 
    "getUserName", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setExpDiscount", 
    "setIsElite", 
    "setIsFromStorage", 
    "setNation", 
    "setPriceDiscount", 
    "setUserName", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getExpDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getIsFromStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getPriceDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setExpDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setIsFromStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setPriceDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getExpDiscount", 
    "getPriceDiscount", 
    "getVehicleLvl", 
    "setExpDiscount", 
    "setPriceDiscount", 
    "setVehicleLvl"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.getExpDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.getPriceDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.getVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.setExpDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.setPriceDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.setVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus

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

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WINBACK_DISCOUNTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

winbackDiscounts

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getAmountInStorage", 
    "getIsSelected", 
    "setAmountInStorage", 
    "setIsSelected"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.blueprint_bonus_model.BlueprintBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.getAmountInStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.getIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.setAmountInStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.setIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleModel", 
    "_packVehicleModel"
  ], 
  "bases": [
    "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker._getVehicleModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker._packVehicleModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getFirstGift", 
    "getLevel", 
    "getPurchaseDiscount", 
    "getResearchDiscount", 
    "getToken", 
    "getTooltip"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getFirstGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getPurchaseDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getResearchDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_createVehicleTooltip", 
    "_getRentTooltip", 
    "_getVehData", 
    "getCrewLevel", 
    "getRentData", 
    "getRentName", 
    "getRentType", 
    "getRentValue", 
    "getTooltip", 
    "getUnlockModules", 
    "getVehicle", 
    "getVehicleCDs", 
    "isRent"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus._createVehicleTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus._getRentTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus._getVehData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getCrewLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getUnlockModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getVehicleCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.isRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_createVehicleTooltip", 
    "_getBlueprintCount", 
    "_getPrices", 
    "currencyDiscount", 
    "getPrices", 
    "getResources", 
    "getXPs", 
    "goodiesCache", 
    "xpDiscount"
  ], 
  "bases": [
    "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus._createVehicleTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus._getBlueprintCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus._getPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus.getPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus.getResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus"
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus.getXPs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_createVehicleModel", 
    "_getPackMethod", 
    "_getVehicleModel", 
    "_itemsCache", 
    "_pack", 
    "_packDiscountData", 
    "_packRentData", 
    "_packVehicleModel", 
    "getToolTip", 
    "packSelectableVehicleReward", 
    "packVehicleRewards"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._createVehicleModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehCD, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._getPackMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._getVehicleModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isRent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._packDiscountData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._packRentData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._packVehicleModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker.packSelectableVehicleReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker.packVehicleRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer._BONUS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

count

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer._getCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer._logger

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

### gui.impl.lobby.winback.winback_bonus_packer.cutVehDiscountsFromBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.cutVehicles

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.cutWinbackBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.cutWinbackTokens

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.winback.winback_bonus_packer.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.defaultdict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.getDiscountFromBlueprint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.getDiscountFromGoody

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.getFragmentType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ifragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.getNationLessName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_bonus_packer.getWinbackBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.getWinbackBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.getWinbackMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.handleVehicleBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_bonus_packer.handleWinbackBonusesData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.handleWinbackDiscounts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_bonus_packer.handleWinbackOfferTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_bonus_packer.packWinbackBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

## Relationships

- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus - **INHERITS** -> account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus - **INHERITS** -> gui.server_events.bonuses.NationalBlueprintBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getOfferIcon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.displayedBonusData (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getOfferName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getGiftCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getInventoryCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getFirstGift (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getLevel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getPurchaseDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getResearchDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.TokensBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.getTokens (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.getCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.TokensBonus._TOKEN_RECORD (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.blueprint_bonus_model.BlueprintBonusModel (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.setAmountInStorage (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.getAmountInStorage (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.winback.vehicle_bonus_model.VehicleBonusModel (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.setRentDuration (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.getRentDuration (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.setRentType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.getRentType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.winback.vehicle_bonus_model.VehicleBonusModel (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setOldExp (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getOldExp (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getNewPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setNewExp (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getNewExp (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getOldPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setNewPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setOldPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.impl.lobby.winback.winback_bonus_packer.RentType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.RentType - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.RentType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._packDiscountData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._getPackMethod (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker.packVehicleRewards (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._packVehicleModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._createVehicleModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._packRentData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._getVehicleModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker.packSelectableVehicleReward (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setIsFromStorage (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setExpDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getIsFromStorage (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getExpDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getPriceDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setPriceDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getNation (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setNation (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker._getNationalLbl (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_bonus_packer.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.defaultdict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.defaultdict.copy (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.format (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._GoodiesBonus__itemTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._GoodiesBonus__makeBoosterVO (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getBoosters (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._getGoodies (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.setExpDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.getExpDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.getPriceDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.setPriceDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.format (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.compensation (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.RewardName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.RewardName - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.RewardName._member_type_ (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker - **INHERITS** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker._packVehicleModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker._getVehicleModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus._getRentTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getCrewLevel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.isRent (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getUnlockModules (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getVehicle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus._getVehData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus._createVehicleTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getVehicleCDs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus - **INHERITS** -> gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus.getPrices (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus.getXPs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus._createVehicleTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus._getPrices (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus._getBlueprintCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus.getResources (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.pack (Runtime class dictionary)