# gui.shared.gui_items.Vehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.Vehicle
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:32

## Objects

### gui.shared.gui_items.Vehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/Vehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 192, 
  "attribute_names": [
    "ANCHOR_TYPE_TO_SLOT_TYPE_MAP", 
    "ApplyArea", 
    "Area", 
    "AttachmentSlot", 
    "BROTHERHOOD_SKILL_NAME", 
    "BaseCustomizationSlot", 
    "BigWorld", 
    "CLAN_LOCK", 
    "CONST_CONTAINER", 
    "CollectorVehicleConsts", 
    "CrystalsEarnedInfo", 
    "Currency", 
    "DISCLAIMER_TAGS", 
    "EMPTY_ITEM_ID", 
    "EPIC_ACTION_VEHICLE_CDS", 
    "EliteStatusProgress", 
    "EmblemSlot", 
    "EmblemSlotHelper", 
    "FittingItem", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GUI_SETTINGS", 
    "HIDDEN_CAMOUFLAGE_ID", 
    "HasStrCD", 
    "ICustomizationService", 
    "IEventsCache", 
    "IGuiItemsFactory", 
    "IIGRController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRentalsController", 
    "ITEM_PRICE_EMPTY", 
    "ITEM_TYPES", 
    "ITradeInController", 
    "IVehiclePostProgressionController", 
    "IWotPlusController", 
    "ItemPrice", 
    "ItemPrices", 
    "ItemTags", 
    "LOCK_REASON", 
    "MAX_SKILLS_EFFICIENCY_XP", 
    "MAX_SKILL_LEVEL", 
    "MONEY_UNDEFINED", 
    "Money", 
    "NOT_FULL_AMMO_MULTIPLIER", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "NPS", 
    "PREBATTLE_SETTING_NAME", 
    "ProjectionDecalSlot", 
    "R", 
    "REGIONS_BY_SLOT_TYPE", 
    "RES_ICONS", 
    "RentPackagesInfo", 
    "RentType", 
    "RentalInfoProvider", 
    "STORE_CONSTANTS", 
    "SUPPORT_EXT_DATA_FEATURES", 
    "SeasonType", 
    "SlotHelper", 
    "SoftException", 
    "TankSetupGroupsId", 
    "Tankman", 
    "TankmanDescr", 
    "UNKNOWN_VEHICLE_CLASS_ORDER", 
    "VEHICLE_BATTLE_TYPES_ORDER", 
    "VEHICLE_BATTLE_TYPES_ORDER_INDICES", 
    "VEHICLE_CLASS_NAME", 
    "VEHICLE_EXTRA_SETTING_FLAG", 
    "VEHICLE_ROLES_LABELS", 
    "VEHICLE_ROLES_LABELS_BY_CLASS", 
    "VEHICLE_SETTINGS_FLAG", 
    "VEHICLE_TABLE_TYPES_ORDER", 
    "VEHICLE_TABLE_TYPES_ORDER_INDICES", 
    "VEHICLE_TABLE_TYPES_ORDER_INDICES_REVERSED", 
    "VEHICLE_TAGS", 
    "VEHICLE_TYPES_ORDER", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "VEHICLE_TYPES_ORDER_INDICES_REVERSED", 
    "Vehicle", 
    "VehicleEquipment", 
    "VehicleMechanicFactory", 
    "WIN_XP_FACTOR_MODE", 
    "_ALL_ROLES_ORDER", 
    "_AT_SPG_GROUPS", 
    "_HEAVY_GROUPS", 
    "_LIGHT_GROUPS", 
    "_MAX_RENT_MULTIPLIER", 
    "_MEDIUM_GROUPS", 
    "_OutfitCacheKey", 
    "_SPG_GROUPS", 
    "_VEHICLE_STATE_TO_ADD_ICON", 
    "_VEHICLE_STATE_TO_ICON", 
    "_getActualName", 
    "_getLevelIconName", 
    "_getOutfit", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "calcRentPackages", 
    "calcVehicleRestorePrice", 
    "chain", 
    "checkForTags", 
    "cmp", 
    "compareByVehTableTypeName", 
    "compareByVehTypeName", 
    "constants", 
    "customizations", 
    "defaultdict", 
    "dependency", 
    "division", 
    "filterIntCDsByItemType", 
    "findFirst", 
    "findVehicleArmorMinMax", 
    "getActionPrc", 
    "getBattlesLeft", 
    "getContourIconPath", 
    "getDossiersCache", 
    "getForbiddenForBattleVehicles", 
    "getIconPath", 
    "getIconResource", 
    "getIconResourceName", 
    "getIconShopPath", 
    "getIconShopResource", 
    "getItemByCompactDescr", 
    "getItemIconName", 
    "getLevelBigIconPath", 
    "getLevelIconPath", 
    "getLevelSmallIconPath", 
    "getLobbyDescription", 
    "getLowEfficiencyCrew", 
    "getLowEfficiencyTankmenIDs", 
    "getNationLessName", 
    "getOrderByVehicleClass", 
    "getShopVehicleIconPath", 
    "getShortUserName", 
    "getSmallIconPath", 
    "getTankmanIndex", 
    "getType44x44IconResource", 
    "getTypeBigIconPath", 
    "getTypeBigIconResource", 
    "getTypeInfoByName", 
    "getTypeOfCompactDescr", 
    "getTypeShortUserName", 
    "getTypeSmallIconPath", 
    "getTypeUserName", 
    "getTypeVPanelIconPath", 
    "getUnicName", 
    "getUniqueIconPath", 
    "getUserName", 
    "getVehicleClassTag", 
    "getVehicleStateAddIcon", 
    "getVehicleStateIcon", 
    "getVehicleType", 
    "getWotPlusExclusiveVehicleTypeUserName", 
    "group", 
    "hasNationGroup", 
    "i18n", 
    "itemgetter", 
    "iterVehTypeCDsInNationGroup", 
    "iteritems", 
    "lfilter", 
    "logging", 
    "lru_cache", 
    "makeHtmlString", 
    "makeSearchableString", 
    "math", 
    "namedtuple", 
    "old_div", 
    "parseRentID", 
    "prbDispatcherProperty", 
    "prb_getters", 
    "random", 
    "reduce", 
    "replaceHyphenToUnderscore", 
    "round_py2_style", 
    "sortCrew", 
    "tankmen", 
    "text_styles", 
    "time_utils", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "zip"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.BROTHERHOOD_SKILL_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

brotherhood

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.HIDDEN_CAMOUFLAGE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.ItemPrices

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ItemPrices__itemAltPrice", 
    "_ItemPrices__itemPrice", 
    "_priceValueGenerator", 
    "getMaxValuesAsMoney", 
    "getMinItemPriceByCurrency", 
    "getSum", 
    "hasAltPrice", 
    "hasPriceIn", 
    "itemAltPrice", 
    "itemPrice", 
    "iteritems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.ItemPrices._priceValueGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.ItemPrices"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.ItemPrices.getMaxValuesAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.ItemPrices"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.ItemPrices.getMinItemPriceByCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.ItemPrices"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.Vehicle.ItemPrices.getSum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.ItemPrices"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.ItemPrices.hasAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.ItemPrices"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.ItemPrices.hasPriceIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.ItemPrices"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.ItemPrices.itemAltPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.ItemPrices"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.ItemPrices.itemPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.ItemPrices"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.ItemPrices.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.ItemPrices"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Tankman

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 136, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Vehicle.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Vehicle.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Vehicle.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Vehicle.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Vehicle.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Vehicle.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Vehicle.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Vehicle.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Vehicle.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Vehicle.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Vehicle.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Tankman"
}

**Additional Topics:** Vehicles

### gui.shared.gui_items.Vehicle.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.shared.gui_items.Vehicle.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

### gui.shared.gui_items.Vehicle.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.Vehicle.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

### gui.shared.gui_items.Vehicle.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

### gui.shared.gui_items.Vehicle.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.shared.gui_items.Vehicle.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

### gui.shared.gui_items.Vehicle.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Animation, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.Vehicle.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.gui_items.Vehicle.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.VehicleEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_VehicleEquipment__battleAbilities", 
    "_VehicleEquipment__battleBoosters", 
    "_VehicleEquipment__consumables", 
    "_VehicleEquipment__optDevices", 
    "_VehicleEquipment__setupLayouts", 
    "_VehicleEquipment__shells", 
    "battleAbilities", 
    "battleBoosters", 
    "consumables", 
    "optDevices", 
    "setupLayouts", 
    "shells"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.VehicleEquipment.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.VehicleEquipment"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.VehicleEquipment.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.VehicleEquipment"
}

### gui.shared.gui_items.Vehicle.VehicleEquipment.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.VehicleEquipment"
}

### gui.shared.gui_items.Vehicle.VehicleEquipment.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.VehicleEquipment"
}

### gui.shared.gui_items.Vehicle.VehicleEquipment.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.VehicleEquipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.VehicleEquipment.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Vehicle.VehicleEquipment"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.VehicleMechanicFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMechanicsChecks", 
    "_getMechanicsParams"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.VehicleMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.VehicleMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.VehicleMechanicFactory._getMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.VehicleMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.WIN_XP_FACTOR_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ALWAYS", 
    "DAILY"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.chain"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Vehicle.chain"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.getForbiddenForBattleVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.getTankmanIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, slotIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Vehicle.getTypeSmallIconPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface, Vehicles

### gui.shared.gui_items.Vehicle.getTypeVPanelIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, File System and Packages, Vehicles

### gui.shared.gui_items.Vehicle.makeSearchableString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (inputString)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Vehicle.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.shared.gui_items.Vehicle.VehicleMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.VehicleMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.VehicleMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.VehicleMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.VehicleMechanicFactory._getMechanicsParams (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.chain - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.chain.from_iterable (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.chain - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.chain.next (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> random (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle.ItemPrices - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ItemPrices.getMinItemPriceByCurrency (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ItemPrices - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ItemPrices.itemAltPrice (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ItemPrices.getMaxValuesAsMoney (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ItemPrices.hasPriceIn (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ItemPrices - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ItemPrices.itemPrice (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ItemPrices.getSum (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ItemPrices._priceValueGenerator (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ItemPrices.iteritems (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ItemPrices.hasAltPrice (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.typeDescr (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.hasTurrets (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.roleLabel (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.radio (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.lastCrew (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isGroupReady (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isLocked (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.roleActions (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.consumables (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.settings (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.gun (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.initCrew (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getAnchors (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.clanLock (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.optDevices (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.postProgression (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.tags (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._buildCrew (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.searchableUserName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isSelected (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.mayRent (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.miscAttrs (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.setOutfits (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isEvent (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isPurchased (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.chassis (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.bonuses (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._compare (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.canSell (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isWotPlus (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.turret (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isInBattle (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.lock (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.type (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.engine (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isInUnit (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.iconContour (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.battleBoosters (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.repairCost (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.setupLayouts (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.discountPercentage (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.hasConsumables (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isScout (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.restorePrice (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.longUserName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isXPToTman (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.setCustomState (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.hasStyle (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.typeUserName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.clearCustomState (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.hasOutfit (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isFavorite (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.hasLockMode (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isObserver (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.unlockedBy (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.canTradeIn (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isExternalRent (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isBroken (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.crew (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isRented (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isSecret (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.rentCompensation (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.name (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.level (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.canTradeOff (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isPremium (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.groupIDs (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isTelecom (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isUnique (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.health (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.invID (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isRentable (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.hasShells (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isFullyElite (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.modules (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.outfits (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.iconUnique (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.minRentDuration (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.xp (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.shells (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isDisabled (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isCrewFull (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getState (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isAlive (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.compactDescr (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.battleAbilities (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isElite (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isSpecial (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.fuelTank (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.rentPackages (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.copyCrew (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.crewIndices (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._sortByType (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.hasCrew (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getCustomState (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.modelState (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.role (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isModeHidden (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.icon (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.userName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getOutfit (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.installPostProgression (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.VehicleEquipment - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.VehicleEquipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.VehicleEquipment.shells (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.VehicleEquipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.VehicleEquipment.setupLayouts (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.VehicleEquipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.VehicleEquipment.consumables (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.VehicleEquipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.VehicleEquipment.optDevices (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.VehicleEquipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.VehicleEquipment.battleAbilities (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.VehicleEquipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.VehicleEquipment.battleBoosters (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.skillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.isRestorable (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.isInNativeTank (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.hasNewSkill (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.getVehicle (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.skin (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.combinedRoles (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.vehicleDescr (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.iconRank (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.firstUserName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.loreDescription (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.isInSkin (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.role (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.nationID (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.getDescription (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.skinID (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.lastUserName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.freeSkills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.isUntrained (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.roles (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.skillRoles (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.skills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.skillsInProgress (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman._equippedSkinID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.invID (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.roleLevel (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.isSearchableByName (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.ROLES (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.availableSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.rankUserName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.skillsLevels (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.isInTank (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.dismissedAt (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.descriptor (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.canLearnSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.newSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.getKpi (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.isDismissed (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman._buildSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.bonusRoles (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.vehicleInvID (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.rebuildSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.realRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.roleUserName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.icon (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.bonusSkills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.skillsMap (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman._compare (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.isFemale (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.fullUserName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Tankman.earnedSkills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.IRentalsController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IRentalsController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IRentalsController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.SeasonType - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.update (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.BaseCustomizationSlot - **INHERITS** -> gui.shared.gui_items.customization.slots.BaseSlot (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.BaseCustomizationSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.BaseCustomizationSlot.descriptor (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.BaseCustomizationSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.BaseCustomizationSlot.areaId (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.BaseCustomizationSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.BaseCustomizationSlot.regionIdx (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.BaseCustomizationSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.BaseCustomizationSlot.anchorPosition (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.BaseCustomizationSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.BaseCustomizationSlot.anchorDirection (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.BaseCustomizationSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.BaseCustomizationSlot.slotId (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.zip - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.zip.next (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.start (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.stop (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.init (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.clear (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.update (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.isRestorable (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.roleID (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getActiveSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.skillLevel (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.isUnique (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.nativeRoles (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.addSkill (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.replacePassport (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.group (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.addXP (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getRestrictions (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.freeXP (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.totalXP (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.freeSkills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.selectedSkills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.validatePassport (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.dropSkill (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.skills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr._updateRank (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.kpi (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.roleLevel (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.hasSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.skillLevels (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getSkillsMask (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.dropSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.truncateXP (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.isMaxedXp (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.bonusSkills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.respecialize (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.validateSkill (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.gid (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getPassport (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.TankmanDescr.earnedSkills (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.TankmanDescr - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.HasStrCD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.HasStrCD - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.HasStrCD.strCD (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.Vehicle - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.buyItems (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.fini (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.createCtx (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getStyles (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.init (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getPaints (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getItems (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getCtx (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ICustomizationService.sellItem (Runtime class dictionary)
- gui.shared.gui_items.Vehicle - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle.AttachmentSlot - **INHERITS** -> gui.shared.gui_items.customization.slots.BaseCustomizationSlot (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.AttachmentSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.AttachmentSlot.enableVisTunnel (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.AttachmentSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.AttachmentSlot.hangerRotation (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.AttachmentSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.AttachmentSlot.tags (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.AttachmentSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.AttachmentSlot.compatibleModels (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.AttachmentSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.AttachmentSlot.scaleFactorId (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.AttachmentSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.AttachmentSlot.position (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.AttachmentSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.AttachmentSlot.rotation (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.AttachmentSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.AttachmentSlot.size (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.AttachmentSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.AttachmentSlot.applyType (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.AttachmentSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.AttachmentSlot.hangerId (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.AttachmentSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.AttachmentSlot.hiddenForUser (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.TankSetupGroupsId - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.EmblemSlotHelper - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.EmblemSlotHelper - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EmblemSlotHelper.tankAreaSlot (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EmblemSlotHelper - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.EmblemSlotHelper._make (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.EmblemSlotHelper - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EmblemSlotHelper.tankAreaId (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EmblemSlotHelper - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.EmblemSlotHelper._replace (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.EmblemSlotHelper - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.EmblemSlotHelper._asdict (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **INHERITS** -> gui.shared.gui_items.customization.slots.BaseCustomizationSlot (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.tags (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.compatibleModels (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.matchingTag (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.direction (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.canBeMirroredVertically (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.formfactors (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.doubleSided (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.rotation (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.showOn (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.scale (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.hiddenForUser (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.applyTo (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.isFitForFormfactor (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.position (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ProjectionDecalSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ProjectionDecalSlot.scaleFactors (Runtime property descriptor)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle.PREBATTLE_SETTING_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.GUI_ITEM_ECONOMY_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.EliteStatusProgress - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.EliteStatusProgress - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EliteStatusProgress.unlocked (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EliteStatusProgress - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.EliteStatusProgress._make (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.EliteStatusProgress - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.EliteStatusProgress._replace (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.EliteStatusProgress - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.EliteStatusProgress._asdict (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.EliteStatusProgress - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EliteStatusProgress.toUnlock (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EliteStatusProgress - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EliteStatusProgress.total (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> items.customizations (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle.ItemTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.RentPackagesInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.RentPackagesInfo - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RentPackagesInfo._make (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RentPackagesInfo - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.RentPackagesInfo.mainRentType (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.RentPackagesInfo - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RentPackagesInfo._replace (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RentPackagesInfo - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RentPackagesInfo._asdict (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RentPackagesInfo - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.RentPackagesInfo.hasAvailableRentPackages (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.RentPackagesInfo - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.RentPackagesInfo.seasonType (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.CollectorVehicleConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.IIGRController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.IIGRController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IIGRController.getXPFactor (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IIGRController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IIGRController.getRoomType (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.FittingItem - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.TARGETS (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle.CrystalsEarnedInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.CrystalsEarnedInfo - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.CrystalsEarnedInfo._make (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.CrystalsEarnedInfo - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.CrystalsEarnedInfo.max (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.CrystalsEarnedInfo - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.CrystalsEarnedInfo.current (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.CrystalsEarnedInfo - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.CrystalsEarnedInfo._replace (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.CrystalsEarnedInfo - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.CrystalsEarnedInfo._asdict (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RentalInfoProvider - **INHERITS** -> gui.shared.gui_items.fitting_item.RentalInfoProvider (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RentalInfoProvider.getLastCycleRentInfo (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RentalInfoProvider._getSeasonExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RentalInfoProvider._getLastFutureCycleRentInfo (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RentalInfoProvider.canRentRenewForSeason (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RentalInfoProvider.getExpiryState (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RentalInfoProvider.getRentalPeriodInCycles (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RentalInfoProvider.getTimeLeft (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.RentalInfoProvider.getActiveSeasonRent (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.getConfig (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle._OutfitCacheKey - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> math (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle.IVehiclePostProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.defaultdict - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.defaultdict.copy (Runtime class dictionary)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITEM_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITEM_TYPES.customizationPlural (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITEM_TYPES.tankman_skills (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITEM_TYPES.tankman_roles (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITEM_TYPES.customization (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITEM_TYPES.tankman_skills_type (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ITEM_TYPES.shell_kindsabbreviation (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.SlotHelper - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.SlotHelper - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.SlotHelper.tankAreaSlot (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.SlotHelper - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.SlotHelper._make (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.SlotHelper - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.SlotHelper.tankAreaId (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.SlotHelper - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.SlotHelper._replace (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.SlotHelper - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.SlotHelper._asdict (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.EmblemSlot - **INHERITS** -> gui.shared.gui_items.customization.slots.BaseSlot (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.EmblemSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EmblemSlot.rayStart (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EmblemSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EmblemSlot.emblemId (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EmblemSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EmblemSlot.slotId (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EmblemSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EmblemSlot.hideIfDamaged (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EmblemSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EmblemSlot.applyToFabric (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EmblemSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EmblemSlot.isMirrored (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EmblemSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EmblemSlot.rayEnd (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EmblemSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EmblemSlot.rayUp (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EmblemSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EmblemSlot.isUVProportional (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.EmblemSlot - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.EmblemSlot.size (Runtime property descriptor)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.get (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.items (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.Vehicle - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.Vehicle.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.ApplyArea - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ApplyArea.getAppliedCount (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.itemgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Vehicle.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ItemPrice.price (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.Vehicle.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.gui_items.Vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.gui_items.Vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.Vehicle.ItemPrice.isActionPrice (Runtime class dictionary)