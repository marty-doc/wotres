# gui.impl.lobby.clan_supply.bonus_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.impl.lobby.clan_supply.bonus_packers
- **Objects:** 90
- **Updated:** 2026-12-02 11:11:02

## Objects

### gui.impl.lobby.clan_supply.bonus_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/clan_supply/bonus_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BONUSES_ORDER", 
    "BaseBonusUIPacker", 
    "BonusUIPacker", 
    "CONST_CONTAINER", 
    "Currency", 
    "Customization3Dand2DbonusUIPacker", 
    "CustomizationsBonusPacker", 
    "IPurchaseCache", 
    "IconBonusModel", 
    "MultiAwardVehiclesBonusUIPacker", 
    "QuestReward", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "TOOLTIPS_CONSTANTS", 
    "TmanTemplateBonusPacker", 
    "TooltipData", 
    "_logger", 
    "_normalizeCurrencyName", 
    "adisp_process", 
    "composeBonuses", 
    "deepcopy", 
    "defaultdict", 
    "extractBonuses", 
    "findFirst", 
    "findVehicle", 
    "first", 
    "getClanSupplyBonusPacker", 
    "getCurrencyReward", 
    "getDefaultBonusPackersMap", 
    "getNonQuestBonuses", 
    "getRecruitInfo", 
    "logging", 
    "mergeBonuses", 
    "replace_none_kwargs", 
    "splitBonuses", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker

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

### gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker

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

### gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.Currency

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

### gui.impl.lobby.clan_supply.bonus_packers.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.clan_supply.bonus_packers.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.bonus_packers.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.bonus_packers.Customization3Dand2DbonusUIPacker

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.bonus_packers.Customization3Dand2DbonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.Customization3Dand2DbonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.bonus_packers.CustomizationsBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.bonus_packers.CustomizationsBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.CustomizationsBonusPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "canBeRequestedFromProduct", 
    "fini", 
    "getCachedPurchase", 
    "getProductCode", 
    "init", 
    "requestPurchaseByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache.canBeRequestedFromProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache.getCachedPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache.getProductCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache.requestPurchaseByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel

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

### gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip", 
    "_SPECIAL_ALIAS", 
    "_getContentId", 
    "_getVehicleCompensationTooltipContent", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packVehicleBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker._MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle, tooltipData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker._getVehicleCompensationTooltipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.clan_supply.bonus_packers.QuestReward

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CURRENCY_REWARDS", 
    "INDUSTRIAL_RESOURCE", 
    "TOUR_COIN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.clan_supply.bonus_packers.RECRUIT_TMAN_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tman_template

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TOOLTIPS_CONSTANTS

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

### gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker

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
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker._packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TooltipData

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

### gui.impl.lobby.clan_supply.bonus_packers.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.TooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers._logger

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

### gui.impl.lobby.clan_supply.bonus_packers._normalizeCurrencyName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.bonus_packers.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.clan_supply.bonus_packers.composeBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.defaultdict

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.bonus_packers.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.extractBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.findVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.clan_supply.bonus_packers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.getClanSupplyBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isProgression=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.getCurrencyReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.bonus_packers.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.bonus_packers.splitBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.clan_supply.bonus_packers.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.defaultdict - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.defaultdict.copy (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.QuestReward - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.bonus_packers.Customization3Dand2DbonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.Customization3Dand2DbonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.Customization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.CustomizationsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.CustomizationsBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.CustomizationsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.IconBonusModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.bonus_packers.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.clan_supply.bonus_packers.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.bonus_packers.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.clan_supply.bonus_packers.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.bonus_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.clan_supply.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.bonus_packers.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.clan_supply.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.bonus_packers.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache.getProductCode (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.Currency - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.Currency - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.Currency - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker._MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker._getVehicleCompensationTooltipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.MultiAwardVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.bonus_packers.TmanTemplateBonusPacker._pack (Runtime class dictionary)