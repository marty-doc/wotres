# gui.shared.tooltips.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.tooltips.common
- **Objects:** 350
- **Updated:** 2026-12-02 11:17:13

## Objects

### gui.shared.tooltips.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/tooltips/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 184, 
  "attribute_names": [
    "ACTION_ENTITY_ITEM", 
    "ACTION_TOOLTIPS_TYPE", 
    "ActionSlotTooltipData", 
    "ActionTooltipData", 
    "AdditionalRewardsTooltip", 
    "AdditionalRewardsTooltipContentWindowData", 
    "ArenaType", 
    "BATTLE_EFFICIENCY_TYPES", 
    "BLOCKS_TOOLTIP_TYPES", 
    "BaseDiscountTooltipData", 
    "BlocksTooltipData", 
    "BoosterTooltip", 
    "BoosterTooltipContent", 
    "CURRENCIES_CONSTANTS", 
    "CURRENCY_SETTINGS", 
    "ClanCommonInfoTooltipData", 
    "CollectionItemTooltipContentWindowData", 
    "CollectionItemTooltipView", 
    "ContactConverter", 
    "ContactTooltipData", 
    "Currency", 
    "DISCOUNT_TYPE", 
    "DecoratedTooltipWindow", 
    "DynamicBlocksTooltipData", 
    "EfficiencyTooltipData", 
    "EnvironmentTooltipData", 
    "FORTIFICATIONS", 
    "FakeTooltipData", 
    "FortOrderParamField", 
    "FortSortieTooltipData", 
    "FrontlineDiscountTooltipData", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS", 
    "HEAVYTRUCKS_TYPE", 
    "HOST_AVAILABILITY", 
    "HeaderMoneyAndXpTooltipData", 
    "IBattleRoyaleController", 
    "ICON_TEXT_FRAMES", 
    "IConnectionManager", 
    "IEventsCache", 
    "IGoodiesCache", 
    "IIGRController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IServerStatsController", 
    "ISettingsCore", 
    "ITechTreeEventsListener", 
    "IWebController", 
    "IgrTooltipData", 
    "MENU", 
    "MESSENGER", 
    "MONEY_UNDEFINED", 
    "MapSmallTooltipData", 
    "MapTooltipData", 
    "MessengerStorageDescriptor", 
    "MissionsToken", 
    "Money", 
    "PING_STATUSES", 
    "ParamTooltipView", 
    "ParamsTooltipContent", 
    "PersonalReservesTooltipView", 
    "PersonalReservesWidgetTooltipContent", 
    "PingData", 
    "PlayerCtxStorage", 
    "PriceDiscountTooltipData", 
    "QuestBoosterTooltip", 
    "QuestBoosterTooltipContent", 
    "QuestVehiclesBonusTooltipData", 
    "R", 
    "REQUISITION_TYPE", 
    "RES_ICONS", 
    "ResMgr", 
    "ResearchButtonTooltipData", 
    "ReserveTooltipData", 
    "SLOT_HIGHLIGHT_TYPES", 
    "SUPPORT_TYPE", 
    "ServersInfoTooltipData", 
    "SettingKeySpecialAbility", 
    "SettingKeySwitchMode", 
    "SettingsBaseKey", 
    "SettingsButtonTooltipData", 
    "SettingsControlTooltipData", 
    "SettingsKeyChargeFire", 
    "SettingsKeyHighlightLocation", 
    "SettingsKeyHighlightTarget", 
    "SettingsKeyShowRadialMenu", 
    "SettingsMinimapCircles", 
    "SettingsShowLocationMarkers", 
    "SettingsSwitchEquipment", 
    "SimpleTooltipContent", 
    "SoftException", 
    "SortieDivisionTooltipData", 
    "StrongholdTooltipData", 
    "TOKEN_SIZES", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "TOOLTIP_TYPE", 
    "TechTreeDiscountInfoTooltip", 
    "TechTreeEventTooltipBase", 
    "TechTreeNationDiscountTooltip", 
    "ToolTipBaseData", 
    "ToolTipFortWrongTime", 
    "ToolTipParameterField", 
    "ToolTipWindow", 
    "USER_TAG", 
    "UsersInfoHelper", 
    "UsersStorage", 
    "VEHPREVIEW_CONSTANTS", 
    "VehPostProgressionEntryPointTooltip", 
    "VehPostProgressionEntryPointTooltipContentWindowData", 
    "VehicleEliteBonusTooltipData", 
    "VehicleHistoricalReferenceTooltipData", 
    "VehiclePointsTooltipContentWindowData", 
    "VehiclePointsTooltipView", 
    "WulfTooltipData", 
    "_BattleStatus", 
    "_CurrencySetting", 
    "_DEFAULT_MARGINS", 
    "_DEFAULT_MARGIN_AFTER_BLOCK", 
    "_DEFAULT_MARGIN_AFTER_SEPARATOR", 
    "_ENV_IMAGES_PATH", 
    "_ENV_IMAGES_PATH_FOR_CHECK", 
    "_ENV_TOOLTIPS_PATH", 
    "_ITEM_TYPE_TO_TOOLTIP_DICT", 
    "_OPERATIONS_SETTINGS", 
    "_PARENTHESES_CLOSE", 
    "_PARENTHESES_OPEN", 
    "_SPACE", 
    "_UNAVAILABLE_DATA_PLACEHOLDER", 
    "_getCurrencySetting", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "clans_fmts", 
    "concatStylesToMultiLine", 
    "constants", 
    "defaultdict", 
    "dependency", 
    "division", 
    "efficiency", 
    "formatActionPrices", 
    "formatField", 
    "formatPingStatus", 
    "formatters", 
    "g_htmlTemplates", 
    "g_preDefinedHosts", 
    "getArenaImage", 
    "getDirection", 
    "getFormattedNeededValue", 
    "getFormattedPriceString", 
    "getNationsFilterAssetPath", 
    "getReserveNameVO", 
    "getSimpleTooltipFactory", 
    "getTillTimeByResource", 
    "getTimeLeftStr", 
    "html", 
    "i18n", 
    "icons", 
    "int2roman", 
    "json", 
    "logging", 
    "makeClanFullName", 
    "makeCompoundPriceBlock", 
    "makeContactStatusDescription", 
    "makeHtmlString", 
    "makePriceBlock", 
    "makeRemovalPriceBlock", 
    "makeString", 
    "map", 
    "math", 
    "missionsSortFunc", 
    "namedtuple", 
    "nations", 
    "pickle", 
    "serverBlockerIcon", 
    "text_styles", 
    "time_utils", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.ACTION_TOOLTIPS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AMMO", 
    "BOOSTER", 
    "CAMOUFLAGE", 
    "ECONOMICS", 
    "EMBLEMS", 
    "ITEM", 
    "RENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.ClanCommonInfoTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "clanCtrl", 
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.tooltips.common.ClanCommonInfoTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.ClanCommonInfoTooltipData"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.tooltips.common.CollectionItemTooltipContentWindowData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.CollectionItemTooltipContentWindowData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID, isDetailed, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.CollectionItemTooltipContentWindowData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.CollectionItemTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_CollectionItemTooltipView__collectionId", 
    "_CollectionItemTooltipView__collectionsSystem", 
    "_CollectionItemTooltipView__getDescription", 
    "_CollectionItemTooltipView__getImage", 
    "_CollectionItemTooltipView__isDetailed", 
    "_CollectionItemTooltipView__item", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.CollectionItemTooltipView._CollectionItemTooltipView__getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.CollectionItemTooltipView"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.CollectionItemTooltipView._CollectionItemTooltipView__getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.CollectionItemTooltipView"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.CollectionItemTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.CollectionItemTooltipView"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.CollectionItemTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.common.CollectionItemTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.shared.tooltips.common.ContactTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ContactTooltipData__addBR", 
    "_ContactTooltipData__addComma", 
    "_ContactTooltipData__makeIconUnitStr", 
    "_ContactTooltipData__makeUnitStr", 
    "getDisplayableData", 
    "lobbyContext", 
    "playerCtx", 
    "usersStorage"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.tooltips.common.ContactTooltipData._ContactTooltipData__addBR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentUnit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.ContactTooltipData"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.tooltips.common.ContactTooltipData._ContactTooltipData__addComma

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.ContactTooltipData"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.tooltips.common.ContactTooltipData._ContactTooltipData__makeIconUnitStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.ContactTooltipData"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.tooltips.common.ContactTooltipData._ContactTooltipData__makeUnitStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.ContactTooltipData"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.tooltips.common.ContactTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, defaultName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.ContactTooltipData"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.tooltips.common.DynamicBlocksTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "changeVisibility", 
    "isDynamic", 
    "isVisible", 
    "stopUpdates", 
    "updateData"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.DynamicBlocksTooltipData.changeVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.DynamicBlocksTooltipData"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.tooltips.common.DynamicBlocksTooltipData.isDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.DynamicBlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.DynamicBlocksTooltipData.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.DynamicBlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.DynamicBlocksTooltipData.stopUpdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.DynamicBlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.DynamicBlocksTooltipData.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.DynamicBlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.EfficiencyTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_packBlocks", 
    "_packers"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.EfficiencyTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.EfficiencyTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.EnvironmentTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

**Additional Topics:** User Interface, Maps and Environment

### gui.shared.tooltips.common.EnvironmentTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.EnvironmentTooltipData"
}

**Additional Topics:** User Interface, Maps and Environment

### gui.shared.tooltips.common.FortOrderParamField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipParameterField"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.FortOrderParamField._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.FortOrderParamField"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.FrontlineDiscountTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BaseDiscountTooltipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.FrontlineDiscountTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.FrontlineDiscountTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.HOST_AVAILABILITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGNORED", 
    "NOT_AVAILABLE", 
    "NOT_RECOMMENDED", 
    "RECOMMENDED", 
    "REQUESTED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getIcon", 
    "_getIconYOffset", 
    "_getValue", 
    "_packBlocks", 
    "battleRoyaleController", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData._getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData._getIconYOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.shared.tooltips.common.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.shared.tooltips.common.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### gui.shared.tooltips.common.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.shared.tooltips.common.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.shared.tooltips.common.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.shared.tooltips.common.ICON_TEXT_FRAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "ACTION_XP_FACTOR", 
    "ALERT", 
    "ARROW_DOWN", 
    "ARROW_DOWN_DISABLED", 
    "ARROW_UP", 
    "ATTENTION", 
    "BONUS_BATTLE", 
    "BPBIT", 
    "BPCOIN", 
    "CLASS1", 
    "CLASS2", 
    "CLASS3", 
    "CLASS4", 
    "CREDITS", 
    "CREDITS_BIG", 
    "CRYSTAL", 
    "DEFRES", 
    "DOUBLE_XP_FACTOR", 
    "ELITE", 
    "ELITE_TANK_XP", 
    "ELITE_XP", 
    "EMPTY", 
    "EQUIP_COIN", 
    "EQUIP_COIN_BIG", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG", 
    "GOLD_DISCOUNT", 
    "LOCK", 
    "RANKED_POINTS", 
    "RENTALS", 
    "REWARD_SHEET", 
    "TANK_DAILYXPFACTOR", 
    "TANK_UNLOCK_PRICE", 
    "TRADE", 
    "VCOIN", 
    "WDR_COIN", 
    "XP", 
    "XP_PRICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.common.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.tooltips.common.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.shared.tooltips.common.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.tooltips.common.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.tooltips.common.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.common.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.tooltips.common.IGoodiesCache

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

### gui.shared.tooltips.common.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.MapTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.MapTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.MapTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.PriceDiscountTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BaseDiscountTooltipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.PriceDiscountTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cost, fullCost, currencyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.PriceDiscountTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.QuestBoosterTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getTooltipContent"
  ], 
  "bases": [
    "gui.shared.tooltips.WulfTooltipData"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.tooltips.common.QuestBoosterTooltipContent.getTooltipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.QuestBoosterTooltipContent"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.tooltips.common.QuestVehiclesBonusTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.tooltips.common.QuestVehiclesBonusTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.QuestVehiclesBonusTooltipData"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.tooltips.common.REQUISITION_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

REQUISITION

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS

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

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.tooltips.common.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.tooltips.common.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.tooltips.common.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.tooltips.common.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.tooltips.common.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.common.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.tooltips.common.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.tooltips.common.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.tooltips.common.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.tooltips.common.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.common.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.shared.tooltips.common.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.tooltips.common.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.common.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.common.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.common.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.common.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.common.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.tooltips.common.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.tooltips.common.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, File System and Packages, Vehicles

### gui.shared.tooltips.common.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.common.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.common.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.tooltips.common.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.tooltips.common.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.SLOT_HIGHLIGHT_TYPES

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

**Additional Topics:** User Interface

### gui.shared.tooltips.common.SettingsBaseKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "TEMPLATE_NAME", 
    "_getAllyDescription", 
    "_getEnemyDescription", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.common.SettingsBaseKey._getAllyDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.SettingsBaseKey"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.common.SettingsBaseKey._getEnemyDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.SettingsBaseKey"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.common.SettingsBaseKey._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.SettingsBaseKey"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.common.SettingsButtonTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.common.SettingsButtonTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.SettingsButtonTooltipData"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.common.SettingsKeyHighlightLocation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.common.SettingsKeyHighlightLocation._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.SettingsKeyHighlightLocation"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.common.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.tooltips.common.SortieDivisionTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SortieDivisionTooltipData__getBonusStr", 
    "_SortieDivisionTooltipData__getPlayerLimitsStr", 
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.common.StrongholdTooltipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.SortieDivisionTooltipData._SortieDivisionTooltipData__getBonusStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.SortieDivisionTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.SortieDivisionTooltipData._SortieDivisionTooltipData__getPlayerLimitsStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minCount, maxCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.SortieDivisionTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.SortieDivisionTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.SortieDivisionTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS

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

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.common.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.shared.tooltips.common.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.tooltips.common.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.tooltips.common.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.tooltips.common.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.common.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.tooltips.common.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.common.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.common.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.common.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.common.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.common.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.tooltips.common.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.common.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.common.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.common.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.TOOLTIPS"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.tooltips.common.TOOLTIPS_CONSTANTS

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

### gui.shared.tooltips.common.ToolTipBaseData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "app", 
    "buildToolTip", 
    "context", 
    "getDisplayableData", 
    "getType", 
    "isDynamic"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.ToolTipBaseData.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.common.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.ToolTipBaseData.buildToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.ToolTipBaseData.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.common.ToolTipBaseData"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.common.ToolTipBaseData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.ToolTipBaseData.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.ToolTipBaseData.isDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.ToolTipFortWrongTime

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.ToolTipFortWrongTime.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrongState, timePeriods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.ToolTipFortWrongTime"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.USER_TAG"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.tooltips.common.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.USER_TAG"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.tooltips.common.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.USER_TAG"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.USER_TAG"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.VEHPREVIEW_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.VehPostProgressionEntryPointTooltipContentWindowData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.tooltips.common.VehPostProgressionEntryPointTooltipContentWindowData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, parentScreen, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.VehPostProgressionEntryPointTooltipContentWindowData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.tooltips.common.VehicleEliteBonusTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.VehicleEliteBonusTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.VehicleEliteBonusTooltipData"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.VehiclePointsTooltipContentWindowData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.VehiclePointsTooltipContentWindowData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.VehiclePointsTooltipContentWindowData"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.VehiclePointsTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_VehiclePointsTooltipView__battlePassController", 
    "_VehiclePointsTooltipView__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.VehiclePointsTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.VehiclePointsTooltipView"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.common.VehiclePointsTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.common.VehiclePointsTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.shared.tooltips.common.WulfTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildToolTip", 
    "getDisplayableData", 
    "getTooltipContent"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.WulfTooltipData.buildToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.WulfTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.WulfTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.WulfTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.WulfTooltipData.getTooltipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.WulfTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common._DEFAULT_MARGIN_AFTER_SEPARATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

17

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common._PARENTHESES_OPEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common._SPACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

 

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common._logger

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

### gui.shared.tooltips.common.getArenaImage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.common.getFormattedPriceString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.getNationsFilterAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.tooltips.common.getReserveNameVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.getSimpleTooltipFactory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, alert=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.makeCompoundPriceBlock

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.makeContactStatusDescription

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.tooltips.common.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Maps and Environment

### gui.shared.tooltips.common.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.common.map"
}

**Additional Topics:** User Interface, Maps and Environment

### gui.shared.tooltips.common.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.common.serverBlockerIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

## Relationships

- gui.shared.tooltips.common.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.level (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.common.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.shared.tooltips.common.CollectionItemTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.shared.tooltips.common.CollectionItemTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.common.CollectionItemTooltipView._CollectionItemTooltipView__getDescription (Runtime class dictionary)
- gui.shared.tooltips.common.CollectionItemTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.common.CollectionItemTooltipView._onLoading (Runtime class dictionary)
- gui.shared.tooltips.common.CollectionItemTooltipView - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.CollectionItemTooltipView.viewModel (Runtime property descriptor)
- gui.shared.tooltips.common.CollectionItemTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.common.CollectionItemTooltipView._CollectionItemTooltipView__getImage (Runtime class dictionary)
- gui.shared.tooltips.common.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.tooltips.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.tooltips.common.PriceDiscountTooltipData - **INHERITS** -> gui.shared.tooltips.common.BaseDiscountTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.PriceDiscountTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.PriceDiscountTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.FrontlineDiscountTooltipData - **INHERITS** -> gui.shared.tooltips.common.BaseDiscountTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.FrontlineDiscountTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.FrontlineDiscountTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.ToolTipBaseData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ToolTipBaseData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.ToolTipBaseData - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.ToolTipBaseData.app (Runtime property descriptor)
- gui.shared.tooltips.common.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ToolTipBaseData.getType (Runtime class dictionary)
- gui.shared.tooltips.common.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ToolTipBaseData.buildToolTip (Runtime class dictionary)
- gui.shared.tooltips.common.ToolTipBaseData - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.ToolTipBaseData.context (Runtime property descriptor)
- gui.shared.tooltips.common.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ToolTipBaseData.isDynamic (Runtime class dictionary)
- gui.shared.tooltips.common - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.tooltips.common.WulfTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipData (Runtime class __bases__)
- gui.shared.tooltips.common.WulfTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.WulfTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.WulfTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.WulfTooltipData.getTooltipContent (Runtime class dictionary)
- gui.shared.tooltips.common.WulfTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.WulfTooltipData.buildToolTip (Runtime class dictionary)
- gui.shared.tooltips.common.DynamicBlocksTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.DynamicBlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.DynamicBlocksTooltipData.stopUpdates (Runtime class dictionary)
- gui.shared.tooltips.common.DynamicBlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.DynamicBlocksTooltipData.updateData (Runtime class dictionary)
- gui.shared.tooltips.common.DynamicBlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.DynamicBlocksTooltipData.isDynamic (Runtime class dictionary)
- gui.shared.tooltips.common.DynamicBlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.DynamicBlocksTooltipData.isVisible (Runtime class dictionary)
- gui.shared.tooltips.common.DynamicBlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.DynamicBlocksTooltipData.changeVisibility (Runtime class dictionary)
- gui.shared.tooltips.common.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.map - **DECLARES_METHOD** -> gui.shared.tooltips.common.map.next (Runtime class dictionary)
- gui.shared.tooltips.common.VehiclePointsTooltipContentWindowData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.VehiclePointsTooltipContentWindowData - **DECLARES_METHOD** -> gui.shared.tooltips.common.VehiclePointsTooltipContentWindowData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.SettingsBaseKey - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.SettingsBaseKey - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsBaseKey._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.SettingsBaseKey - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsBaseKey._getAllyDescription (Runtime class dictionary)
- gui.shared.tooltips.common.SettingsBaseKey - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsBaseKey._getEnemyDescription (Runtime class dictionary)
- gui.shared.tooltips.common.EfficiencyTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.EfficiencyTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.EfficiencyTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.SettingsKeyHighlightLocation - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.SettingsKeyHighlightLocation - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsKeyHighlightLocation._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.SLOT_HIGHLIGHT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.USER_TAG - **DECLARES_METHOD** -> gui.shared.tooltips.common.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.shared.tooltips.common.USER_TAG - **DECLARES_METHOD** -> gui.shared.tooltips.common.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.shared.tooltips.common.USER_TAG - **DECLARES_METHOD** -> gui.shared.tooltips.common.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.shared.tooltips.common.USER_TAG - **DECLARES_METHOD** -> gui.shared.tooltips.common.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.shared.tooltips.common.VEHPREVIEW_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.QuestVehiclesBonusTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.QuestVehiclesBonusTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.QuestVehiclesBonusTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData._getIconYOffset (Runtime class dictionary)
- gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData._getIcon (Runtime class dictionary)
- gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.HeaderMoneyAndXpTooltipData._getValue (Runtime class dictionary)
- gui.shared.tooltips.common.QuestBoosterTooltipContent - **INHERITS** -> gui.shared.tooltips.WulfTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.QuestBoosterTooltipContent - **DECLARES_METHOD** -> gui.shared.tooltips.common.QuestBoosterTooltipContent.getTooltipContent (Runtime class dictionary)
- gui.shared.tooltips.common - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.shared.tooltips.common.SortieDivisionTooltipData - **INHERITS** -> gui.shared.tooltips.common.StrongholdTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.SortieDivisionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.SortieDivisionTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.SortieDivisionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.SortieDivisionTooltipData._SortieDivisionTooltipData__getBonusStr (Runtime class dictionary)
- gui.shared.tooltips.common.SortieDivisionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.SortieDivisionTooltipData._SortieDivisionTooltipData__getPlayerLimitsStr (Runtime class dictionary)
- gui.shared.tooltips.common - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.tooltips.common.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.start (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.stop (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.init (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.clear (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.update (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.tooltips.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.tooltips.common.HOST_AVAILABILITY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.fini (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.clear (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.init (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.shared.tooltips.common.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.shared.tooltips.common.FortOrderParamField - **INHERITS** -> gui.shared.tooltips.ToolTipParameterField (Runtime class __bases__)
- gui.shared.tooltips.common.FortOrderParamField - **DECLARES_METHOD** -> gui.shared.tooltips.common.FortOrderParamField._getValue (Runtime class dictionary)
- gui.shared.tooltips.common - **IMPORTS** -> json (Runtime module namespace reference)
- gui.shared.tooltips.common - **IMPORTS** -> helpers.html (Runtime module namespace reference)
- gui.shared.tooltips.common.ContactTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.ContactTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ContactTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.ContactTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ContactTooltipData._ContactTooltipData__makeIconUnitStr (Runtime class dictionary)
- gui.shared.tooltips.common.ContactTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ContactTooltipData._ContactTooltipData__makeUnitStr (Runtime class dictionary)
- gui.shared.tooltips.common.ContactTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ContactTooltipData._ContactTooltipData__addComma (Runtime class dictionary)
- gui.shared.tooltips.common.ContactTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ContactTooltipData._ContactTooltipData__addBR (Runtime class dictionary)
- gui.shared.tooltips.common.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.tooltips.common.MapTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.MapTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.MapTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.ICON_TEXT_FRAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.SettingsButtonTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.SettingsButtonTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsButtonTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.EnvironmentTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.EnvironmentTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.EnvironmentTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.VehiclePointsTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.shared.tooltips.common.VehiclePointsTooltipView - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.VehiclePointsTooltipView.viewModel (Runtime property descriptor)
- gui.shared.tooltips.common.VehiclePointsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.common.VehiclePointsTooltipView._onLoading (Runtime class dictionary)
- gui.shared.tooltips.common.CollectionItemTooltipContentWindowData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.CollectionItemTooltipContentWindowData - **DECLARES_METHOD** -> gui.shared.tooltips.common.CollectionItemTooltipContentWindowData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.ToolTipFortWrongTime - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.ToolTipFortWrongTime - **DECLARES_METHOD** -> gui.shared.tooltips.common.ToolTipFortWrongTime.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.ACTION_TOOLTIPS_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.common.VehPostProgressionEntryPointTooltipContentWindowData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.VehPostProgressionEntryPointTooltipContentWindowData - **DECLARES_METHOD** -> gui.shared.tooltips.common.VehPostProgressionEntryPointTooltipContentWindowData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.VehicleEliteBonusTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.VehicleEliteBonusTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.VehicleEliteBonusTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.tooltips.common.ClanCommonInfoTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.ClanCommonInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ClanCommonInfoTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.common.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.shared.tooltips.common.IBattleRoyaleController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.invalidate (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.addListener (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.getAccountProfile (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.requestUsers (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.getClanCommonData (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.stop (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.getClanDbID (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.isLoggedOn (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.fini (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.sendRequest (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.login (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.removeListener (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.getLimits (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.isAvailable (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.getClanDossier (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.resyncLogin (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.getWebRequester (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IWebController.isStarted (Runtime property descriptor)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.start (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.init (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.changeState (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.getStateID (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.onStateUpdated (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.isEnabled (Runtime class dictionary)
- gui.shared.tooltips.common.IWebController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.shared.tooltips.common.IgrTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.IgrTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.IgrTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.FORTIFICATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.FORTIFICATIONS - **DECLARES_METHOD** -> gui.shared.tooltips.common.FORTIFICATIONS.getDirection (Runtime class dictionary)
- gui.shared.tooltips.common.ParamTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.shared.tooltips.common.ParamTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.common.ParamTooltipView._onLoading (Runtime class dictionary)
- gui.shared.tooltips.common.ParamTooltipView - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.ParamTooltipView.viewModel (Runtime property descriptor)
- gui.shared.tooltips.common - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.tooltips.common.ActionTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.ActionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ActionTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.VehPostProgressionEntryPointTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.shared.tooltips.common.VehPostProgressionEntryPointTooltip - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.VehPostProgressionEntryPointTooltip.viewModel (Runtime property descriptor)
- gui.shared.tooltips.common.VehPostProgressionEntryPointTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.VehPostProgressionEntryPointTooltip._onLoading (Runtime class dictionary)
- gui.shared.tooltips.common.VehPostProgressionEntryPointTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.VehPostProgressionEntryPointTooltip._VehPostProgressionEntryPointTooltip__getStatus (Runtime class dictionary)
- gui.shared.tooltips.common - **EXPOSES_RUNTIME_INSTANCE** -> gui.HtmlTemplatesCache (Instance found in module global namespace)
- gui.shared.tooltips.common.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.init (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.ISettingsCore.options (Runtime property descriptor)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.tooltips.common.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.common.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.tooltips.common.SettingsMinimapCircles - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.SettingsMinimapCircles - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsMinimapCircles._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.SettingsMinimapCircles - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsMinimapCircles.getTextBlocksForCircleDescr (Runtime class dictionary)
- gui.shared.tooltips.common - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.shared.tooltips.common.VehicleHistoricalReferenceTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.VehicleHistoricalReferenceTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.VehicleHistoricalReferenceTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.shared.tooltips.common.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.shared.tooltips.common.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.shared.tooltips.common.SimpleTooltipContent - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.shared.tooltips.common.SimpleTooltipContent - **DECLARES_METHOD** -> gui.shared.tooltips.common.SimpleTooltipContent._onLoading (Runtime class dictionary)
- gui.shared.tooltips.common.SimpleTooltipContent - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.SimpleTooltipContent.viewModel (Runtime property descriptor)
- gui.shared.tooltips.common.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.getGroups (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.reduce (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.all (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.getUser (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.removeUser (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.getCount (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.removeTags (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.setUser (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.isClanMember (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage._getCachedData (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage._setCachedData (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.addUser (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.clear (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.getList (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.switch (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.shared.tooltips.common.UsersStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.shared.tooltips.common.SettingKeySwitchMode - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.SettingKeySwitchMode - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingKeySwitchMode._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.common - **IMPORTS** -> gui.shared.tooltips.efficiency (Runtime module namespace reference)
- gui.shared.tooltips.common.StrongholdTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.StrongholdTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.StrongholdTooltipData._getEntity (Runtime class dictionary)
- gui.shared.tooltips.common.StrongholdTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.StrongholdTooltipData._getData (Runtime class dictionary)
- gui.shared.tooltips.common - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.shared.tooltips.common - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.shared.tooltips.common.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.header_level (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.browser_customtitle (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.nations (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.tank_params (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.datetime_months_full (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.contextmenu (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.tankmen (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.internetProviderTariff (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.denunciation (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.datetime_months (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.classesShort (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.loading_battletypes (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.internetProviderName (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.levels_roman (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.levels (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.datetime_months_short (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.header_vehicletype (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.shared.tooltips.common.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.common.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.shared.tooltips.common - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.common - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- gui.shared.tooltips.common.SettingsKeyShowRadialMenu - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.SettingsKeyShowRadialMenu - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsKeyShowRadialMenu._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.BlocksTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.BlocksTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.BlocksTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.BlocksTooltipData._getContentMargin (Runtime class dictionary)
- gui.shared.tooltips.common.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.BlocksTooltipData._setMargins (Runtime class dictionary)
- gui.shared.tooltips.common.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.BlocksTooltipData._setWidth (Runtime class dictionary)
- gui.shared.tooltips.common.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.BlocksTooltipData._setContentMargin (Runtime class dictionary)
- gui.shared.tooltips.common.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.BlocksTooltipData._getHighLightType (Runtime class dictionary)
- gui.shared.tooltips.common.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.BlocksTooltipData._getWidth (Runtime class dictionary)
- gui.shared.tooltips.common.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.BlocksTooltipData.addAdvancedBlock (Runtime class dictionary)
- gui.shared.tooltips.common.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.tooltips.common.defaultdict - **DECLARES_METHOD** -> gui.shared.tooltips.common.defaultdict.copy (Runtime class dictionary)
- gui.shared.tooltips.common._BattleStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common._BattleStatus - **DECLARES_METHOD** -> gui.shared.tooltips.common._BattleStatus.getMsgText (Runtime class dictionary)
- gui.shared.tooltips.common._BattleStatus - **DECLARES_METHOD** -> gui.shared.tooltips.common._BattleStatus.getResText (Runtime class dictionary)
- gui.shared.tooltips.common.SettingsControlTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.SettingsControlTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsControlTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.ContactConverter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.ContactConverter - **DECLARES_METHOD** -> gui.shared.tooltips.common.ContactConverter.getColor (Runtime class dictionary)
- gui.shared.tooltips.common.ContactConverter - **DECLARES_METHOD** -> gui.shared.tooltips.common.ContactConverter.getGuiResourceID (Runtime class dictionary)
- gui.shared.tooltips.common.ContactConverter - **DECLARES_METHOD** -> gui.shared.tooltips.common.ContactConverter.makeIconTag (Runtime class dictionary)
- gui.shared.tooltips.common.ContactConverter - **DECLARES_METHOD** -> gui.shared.tooltips.common.ContactConverter.getIcons (Runtime class dictionary)
- gui.shared.tooltips.common.ContactConverter - **DECLARES_METHOD** -> gui.shared.tooltips.common.ContactConverter._getColors (Runtime class dictionary)
- gui.shared.tooltips.common.ContactConverter - **DECLARES_METHOD** -> gui.shared.tooltips.common.ContactConverter.makeVO (Runtime class dictionary)
- gui.shared.tooltips.common.ContactConverter - **DECLARES_METHOD** -> gui.shared.tooltips.common.ContactConverter.makeBaseUserProps (Runtime class dictionary)
- gui.shared.tooltips.common.TechTreeDiscountInfoTooltip - **INHERITS** -> gui.shared.tooltips.common.TechTreeEventTooltipBase (Runtime class __bases__)
- gui.shared.tooltips.common.TechTreeDiscountInfoTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.TechTreeDiscountInfoTooltip._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.TechTreeDiscountInfoTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.TechTreeDiscountInfoTooltip._TechTreeDiscountInfoTooltip__packActionBlock (Runtime class dictionary)
- gui.shared.tooltips.common.IServerStatsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.common.IServerStatsController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IServerStatsController.getStats (Runtime class dictionary)
- gui.shared.tooltips.common.IServerStatsController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IServerStatsController.getFormattedStats (Runtime class dictionary)
- gui.shared.tooltips.common._CurrencySetting - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.tooltips.common._CurrencySetting - **DECLARES_METHOD** -> gui.shared.tooltips.common._CurrencySetting._make (Runtime class dictionary)
- gui.shared.tooltips.common._CurrencySetting - **DECLARES_PROPERTY** -> gui.shared.tooltips.common._CurrencySetting.text (Runtime property descriptor)
- gui.shared.tooltips.common._CurrencySetting - **DECLARES_PROPERTY** -> gui.shared.tooltips.common._CurrencySetting.frame (Runtime property descriptor)
- gui.shared.tooltips.common._CurrencySetting - **DECLARES_PROPERTY** -> gui.shared.tooltips.common._CurrencySetting.iconYOffset (Runtime property descriptor)
- gui.shared.tooltips.common._CurrencySetting - **DECLARES_METHOD** -> gui.shared.tooltips.common._CurrencySetting._replace (Runtime class dictionary)
- gui.shared.tooltips.common._CurrencySetting - **DECLARES_METHOD** -> gui.shared.tooltips.common._CurrencySetting._asdict (Runtime class dictionary)
- gui.shared.tooltips.common._CurrencySetting - **DECLARES_PROPERTY** -> gui.shared.tooltips.common._CurrencySetting.icon (Runtime property descriptor)
- gui.shared.tooltips.common._CurrencySetting - **DECLARES_PROPERTY** -> gui.shared.tooltips.common._CurrencySetting.textStyle (Runtime property descriptor)
- gui.shared.tooltips.common.SettingKeySpecialAbility - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.SettingKeySpecialAbility - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingKeySpecialAbility._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.SettingsShowLocationMarkers - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.SettingsShowLocationMarkers - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsShowLocationMarkers._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.MESSENGER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.tooltips.common.MESSENGER.client_action (Runtime class dictionary)
- gui.shared.tooltips.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.tooltips.common.MESSENGER.client_error_limit (Runtime class dictionary)
- gui.shared.tooltips.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.tooltips.common.MESSENGER.client_error_shared (Runtime class dictionary)
- gui.shared.tooltips.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.tooltips.common.MESSENGER.chat_action (Runtime class dictionary)
- gui.shared.tooltips.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.tooltips.common.MESSENGER.personalMissionText (Runtime class dictionary)
- gui.shared.tooltips.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.tooltips.common.MESSENGER.chat_error (Runtime class dictionary)
- gui.shared.tooltips.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.tooltips.common.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- gui.shared.tooltips.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.tooltips.common.MESSENGER.client_error_contact (Runtime class dictionary)
- gui.shared.tooltips.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.tooltips.common.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- gui.shared.tooltips.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.tooltips.common.MESSENGER.client_error_channel (Runtime class dictionary)
- gui.shared.tooltips.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.tooltips.common.MESSENGER.command_success (Runtime class dictionary)
- gui.shared.tooltips.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.tooltips.common.MESSENGER.listview_emptylist (Runtime class dictionary)
- gui.shared.tooltips.common.TOKEN_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.common.TechTreeEventTooltipBase - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.TechTreeEventTooltipBase - **DECLARES_METHOD** -> gui.shared.tooltips.common.TechTreeEventTooltipBase._actionExpireBlock (Runtime class dictionary)
- gui.shared.tooltips.common.TechTreeEventTooltipBase - **DECLARES_METHOD** -> gui.shared.tooltips.common.TechTreeEventTooltipBase._actionNameBlock (Runtime class dictionary)
- gui.shared.tooltips.common.ITechTreeEventsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.shared.tooltips.common.ITechTreeEventsListener.getActiveAction (Runtime class dictionary)
- gui.shared.tooltips.common.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.shared.tooltips.common.ITechTreeEventsListener.setNationViewed (Runtime class dictionary)
- gui.shared.tooltips.common.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.shared.tooltips.common.ITechTreeEventsListener.getFinishTime (Runtime class dictionary)
- gui.shared.tooltips.common.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.shared.tooltips.common.ITechTreeEventsListener.getVehicles (Runtime class dictionary)
- gui.shared.tooltips.common.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.shared.tooltips.common.ITechTreeEventsListener.getNations (Runtime class dictionary)
- gui.shared.tooltips.common.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.shared.tooltips.common.ITechTreeEventsListener.hasActiveAction (Runtime class dictionary)
- gui.shared.tooltips.common.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.shared.tooltips.common.ITechTreeEventsListener.fini (Runtime class dictionary)
- gui.shared.tooltips.common.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.shared.tooltips.common.ITechTreeEventsListener.init (Runtime class dictionary)
- gui.shared.tooltips.common.ITechTreeEventsListener - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.ITechTreeEventsListener.actions (Runtime property descriptor)
- gui.shared.tooltips.common.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.shared.tooltips.common.ITechTreeEventsListener.getTimeTillEnd (Runtime class dictionary)
- gui.shared.tooltips.common.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.shared.tooltips.common.ITechTreeEventsListener.getUserName (Runtime class dictionary)
- gui.shared.tooltips.common.CURRENCIES_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.TOOLTIP_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.common.BoosterTooltipContent - **INHERITS** -> gui.shared.tooltips.WulfTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.BoosterTooltipContent - **DECLARES_METHOD** -> gui.shared.tooltips.common.BoosterTooltipContent.getTooltipContent (Runtime class dictionary)
- gui.shared.tooltips.common.ServersInfoTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.ServersInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ServersInfoTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.ServersInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ServersInfoTooltipData._ServersInfoTooltipData__packServerBlock (Runtime class dictionary)
- gui.shared.tooltips.common.ServersInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ServersInfoTooltipData._ServersInfoTooltipData__formatServerName (Runtime class dictionary)
- gui.shared.tooltips.common.ServersInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ServersInfoTooltipData._ServersInfoTooltipData__packServerListBlock (Runtime class dictionary)
- gui.shared.tooltips.common.ServersInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ServersInfoTooltipData._ServersInfoTooltipData__getPingData (Runtime class dictionary)
- gui.shared.tooltips.common.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.common.Currency - **DECLARES_METHOD** -> gui.shared.tooltips.common.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.tooltips.common.Currency - **DECLARES_METHOD** -> gui.shared.tooltips.common.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.tooltips.common.Currency - **DECLARES_METHOD** -> gui.shared.tooltips.common.Currency.convertExternal (Runtime class dictionary)
- gui.shared.tooltips.common.QuestBoosterTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.shared.tooltips.common.QuestBoosterTooltip - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.QuestBoosterTooltip.viewModel (Runtime property descriptor)
- gui.shared.tooltips.common.QuestBoosterTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.QuestBoosterTooltip._onLoading (Runtime class dictionary)
- gui.shared.tooltips.common.BLOCKS_TOOLTIP_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.ToolTipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.shared.tooltips.common.ToolTipWindow - **DECLARES_METHOD** -> gui.shared.tooltips.common.ToolTipWindow.move (Runtime class dictionary)
- gui.shared.tooltips.common.ToolTipWindow - **DECLARES_METHOD** -> gui.shared.tooltips.common.ToolTipWindow._onReady (Runtime class dictionary)
- gui.shared.tooltips.common.ActionSlotTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.ActionSlotTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ActionSlotTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.shared.tooltips.common.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.shared.tooltips.common.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.shared.tooltips.common.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.shared.tooltips.common.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.shared.tooltips.common.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.shared.tooltips.common.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.shared.tooltips.common.AdditionalRewardsTooltipContentWindowData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.AdditionalRewardsTooltipContentWindowData - **DECLARES_METHOD** -> gui.shared.tooltips.common.AdditionalRewardsTooltipContentWindowData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.TechTreeNationDiscountTooltip - **INHERITS** -> gui.shared.tooltips.common.TechTreeEventTooltipBase (Runtime class __bases__)
- gui.shared.tooltips.common.TechTreeNationDiscountTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.TechTreeNationDiscountTooltip._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.fini (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.clear (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.shared.tooltips.common.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.tooltips.common.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.shared.tooltips.common - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.tooltips.common.ParamsTooltipContent - **INHERITS** -> gui.shared.tooltips.WulfTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.ParamsTooltipContent - **DECLARES_METHOD** -> gui.shared.tooltips.common.ParamsTooltipContent.getTooltipContent (Runtime class dictionary)
- gui.shared.tooltips.common - **IMPORTS** -> math (Runtime module namespace reference)
- gui.shared.tooltips.common.ToolTipParameterField - **INHERITS** -> gui.shared.tooltips.ToolTipDataField (Runtime class __bases__)
- gui.shared.tooltips.common.ToolTipParameterField - **DECLARES_METHOD** -> gui.shared.tooltips.common.ToolTipParameterField._getParameterValue (Runtime class dictionary)
- gui.shared.tooltips.common - **IMPORTS** -> gui.clans.formatters (Runtime module namespace reference)
- gui.shared.tooltips.common.MapSmallTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.MapSmallTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.MapSmallTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.clear (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- gui.shared.tooltips.common.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.tooltips.common.PlayerCtxStorage.isBanned (Runtime class dictionary)
- gui.shared.tooltips.common.BaseDiscountTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.BaseDiscountTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.BaseDiscountTooltipData._formatPrice (Runtime class dictionary)
- gui.shared.tooltips.common.BaseDiscountTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.BaseDiscountTooltipData._packDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.PersonalReservesWidgetTooltipContent - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.PersonalReservesWidgetTooltipContent - **DECLARES_METHOD** -> gui.shared.tooltips.common.PersonalReservesWidgetTooltipContent.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.ACTION_ENTITY_ITEM - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.DISCOUNT_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.common.MissionsToken - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.MissionsToken - **DECLARES_METHOD** -> gui.shared.tooltips.common.MissionsToken._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.MissionsToken - **DECLARES_METHOD** -> gui.shared.tooltips.common.MissionsToken._MissionsToken__packTitleBlock (Runtime class dictionary)
- gui.shared.tooltips.common.MissionsToken - **DECLARES_METHOD** -> gui.shared.tooltips.common.MissionsToken._MissionsToken__packQuestsBlock (Runtime class dictionary)
- gui.shared.tooltips.common.MissionsToken - **DECLARES_METHOD** -> gui.shared.tooltips.common.MissionsToken._MissionsToken__packBottomBlock (Runtime class dictionary)
- gui.shared.tooltips.common.CURRENCY_SETTINGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.common.CURRENCY_SETTINGS.getBuySetting (Runtime class dictionary)
- gui.shared.tooltips.common.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.common.CURRENCY_SETTINGS.getRentSetting (Runtime class dictionary)
- gui.shared.tooltips.common.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.common.CURRENCY_SETTINGS.getRemovalSetting (Runtime class dictionary)
- gui.shared.tooltips.common.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.common.CURRENCY_SETTINGS.getUpgradableSetting (Runtime class dictionary)
- gui.shared.tooltips.common.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.common.CURRENCY_SETTINGS.getDeconstracutSetting (Runtime class dictionary)
- gui.shared.tooltips.common.FortSortieTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.common.FortSortieTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.FortSortieTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.shared.tooltips.common.BoosterTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.shared.tooltips.common.BoosterTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.BoosterTooltip._onLoading (Runtime class dictionary)
- gui.shared.tooltips.common.BoosterTooltip - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.BoosterTooltip.viewModel (Runtime property descriptor)
- gui.shared.tooltips.common.BoosterTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.BoosterTooltip._loadExpirableBoosters (Runtime class dictionary)
- gui.shared.tooltips.common.BoosterTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.BoosterTooltip.onBoosterChangeNotify (Runtime class dictionary)
- gui.shared.tooltips.common.BoosterTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.BoosterTooltip._getEvents (Runtime class dictionary)
- gui.shared.tooltips.common.BoosterTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.BoosterTooltip._loadBoosterDefaults (Runtime class dictionary)
- gui.shared.tooltips.common.BoosterTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.common.BoosterTooltip.loadBooster (Runtime class dictionary)
- gui.shared.tooltips.common.FakeTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.tooltips.common.SettingsKeyChargeFire - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.SettingsKeyChargeFire - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsKeyChargeFire._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.PingData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.tooltips.common.PingData - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.PingData.status (Runtime property descriptor)
- gui.shared.tooltips.common.PingData - **DECLARES_METHOD** -> gui.shared.tooltips.common.PingData._make (Runtime class dictionary)
- gui.shared.tooltips.common.PingData - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.PingData.value (Runtime property descriptor)
- gui.shared.tooltips.common.PingData - **DECLARES_METHOD** -> gui.shared.tooltips.common.PingData._replace (Runtime class dictionary)
- gui.shared.tooltips.common.PingData - **DECLARES_METHOD** -> gui.shared.tooltips.common.PingData._asdict (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.Money - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.Money.gold (Runtime property descriptor)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.getShortage (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.replace (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money._setValue (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.apply (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.Money.eventCoin (Runtime property descriptor)
- gui.shared.tooltips.common.Money - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.Money.equipCoin (Runtime property descriptor)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.iterallitems (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.getNegative (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.hasMoney (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.get (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.Money.bpcoin (Runtime property descriptor)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.replaceAll (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.iteritems (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.copy (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.Money.crystal (Runtime property descriptor)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.getPositive (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.toAbs (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.getCurrency (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.isDefined (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.makeMoney (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.isCompound (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money._Money__convert (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.isSet (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.Money.currencies (Runtime property descriptor)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.exchange (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.makeFrom (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money._copy (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.toNonNegative (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.toDictsList (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.toSignDict (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.Money.credits (Runtime property descriptor)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.items (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.toDict (Runtime class dictionary)
- gui.shared.tooltips.common.Money - **DECLARES_METHOD** -> gui.shared.tooltips.common.Money.getSignValue (Runtime class dictionary)
- gui.shared.tooltips.common.PING_STATUSES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.IIGRController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.common.IIGRController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IIGRController.getXPFactor (Runtime class dictionary)
- gui.shared.tooltips.common.IIGRController - **DECLARES_METHOD** -> gui.shared.tooltips.common.IIGRController.getRoomType (Runtime class dictionary)
- gui.shared.tooltips.common.PersonalReservesTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.shared.tooltips.common.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.common.PersonalReservesTooltipView._update (Runtime class dictionary)
- gui.shared.tooltips.common.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.common.PersonalReservesTooltipView._onLoading (Runtime class dictionary)
- gui.shared.tooltips.common.PersonalReservesTooltipView - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.PersonalReservesTooltipView.viewModel (Runtime property descriptor)
- gui.shared.tooltips.common.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.common.PersonalReservesTooltipView._canAddEmptySection (Runtime class dictionary)
- gui.shared.tooltips.common.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.common.PersonalReservesTooltipView._getEvents (Runtime class dictionary)
- gui.shared.tooltips.common.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.common.PersonalReservesTooltipView._isInClan (Runtime class dictionary)
- gui.shared.tooltips.common.DecoratedTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.shared.tooltips.common.DecoratedTooltipWindow - **DECLARES_METHOD** -> gui.shared.tooltips.common.DecoratedTooltipWindow.move (Runtime class dictionary)
- gui.shared.tooltips.common.DecoratedTooltipWindow - **DECLARES_METHOD** -> gui.shared.tooltips.common.DecoratedTooltipWindow._onReady (Runtime class dictionary)
- gui.shared.tooltips.common - **IMPORTS** -> gui.shared.tooltips.formatters (Runtime module namespace reference)
- gui.shared.tooltips.common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.common.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_METHOD** -> gui.shared.tooltips.common.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_METHOD** -> gui.shared.tooltips.common.IConnectionManager.isConnected (Runtime class dictionary)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_METHOD** -> gui.shared.tooltips.common.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_METHOD** -> gui.shared.tooltips.common.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_METHOD** -> gui.shared.tooltips.common.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IConnectionManager.areaID (Runtime property descriptor)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IConnectionManager.loginName (Runtime property descriptor)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_METHOD** -> gui.shared.tooltips.common.IConnectionManager.disconnect (Runtime class dictionary)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_METHOD** -> gui.shared.tooltips.common.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IConnectionManager.url (Runtime property descriptor)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_METHOD** -> gui.shared.tooltips.common.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_METHOD** -> gui.shared.tooltips.common.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IConnectionManager.databaseID (Runtime property descriptor)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_METHOD** -> gui.shared.tooltips.common.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.shared.tooltips.common.IConnectionManager - **DECLARES_METHOD** -> gui.shared.tooltips.common.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.shared.tooltips.common.SettingsSwitchEquipment - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.SettingsSwitchEquipment - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsSwitchEquipment._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.ResearchButtonTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.ResearchButtonTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ResearchButtonTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.BATTLE_EFFICIENCY_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.tooltips.common.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.common.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IItemsCache.items (Runtime property descriptor)
- gui.shared.tooltips.common.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.tooltips.common.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IItemsCache.update (Runtime class dictionary)
- gui.shared.tooltips.common.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IItemsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.common.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IItemsCache.init (Runtime class dictionary)
- gui.shared.tooltips.common.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.common.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.tooltips.common.ReserveTooltipData - **INHERITS** -> gui.shared.tooltips.common.StrongholdTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.ReserveTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ReserveTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.common.ReserveTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.common.ReserveTooltipData._ReserveTooltipData__getSelectReason (Runtime class dictionary)
- gui.shared.tooltips.common.SettingsKeyHighlightTarget - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.common.SettingsKeyHighlightTarget - **DECLARES_METHOD** -> gui.shared.tooltips.common.SettingsKeyHighlightTarget._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.update (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.tooltips.common.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.tooltips.common.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.common.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)