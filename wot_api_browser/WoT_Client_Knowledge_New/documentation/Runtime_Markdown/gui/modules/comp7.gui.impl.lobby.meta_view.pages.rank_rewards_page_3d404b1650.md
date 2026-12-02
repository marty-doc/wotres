# comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page
- **Objects:** 264
- **Updated:** 2026-12-02 10:58:19

## Objects

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/rank_rewards_page.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "Comp7QuestType", 
    "FifthRankTooltip", 
    "GUI_ITEM_TYPE", 
    "GeneralRankTooltip", 
    "IComp7Controller", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "MetaRootViews", 
    "PageSubModelPresenter", 
    "R", 
    "Rank", 
    "RankRewardsItemModel", 
    "RankRewardsModel", 
    "RankRewardsPage", 
    "SixthRankTooltip", 
    "_BonusData", 
    "_DEFAULT_PREVIEW_VEHICLE", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "comp7_events", 
    "comp7_model_helpers", 
    "comp7_shared", 
    "dependency", 
    "first", 
    "getPreviewOutfit", 
    "getRankDivisions", 
    "getStylePreviewVehicle", 
    "isComp7VisibleQuest", 
    "logging", 
    "lzip", 
    "makeVehicleTypeCompDescrByName", 
    "namedtuple", 
    "packRanksRewardsQuestBonuses", 
    "parseComp7PeriodicQuestID", 
    "parseComp7RanksQuestID", 
    "parseQuestsByDivision", 
    "partial", 
    "setProgressionItemData", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Comp7QuestType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVITY", 
    "PERIODIC", 
    "RANKS", 
    "TOKENS", 
    "WEEKLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isVisible"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Comp7QuestType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Comp7QuestType"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Comp7QuestType.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Comp7QuestType"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.FifthRankTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_FifthRankTooltip__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.FifthRankTooltip._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.FifthRankTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.FifthRankTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.FifthRankTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.GeneralRankTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_GeneralRankTooltip__params", 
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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.GeneralRankTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.GeneralRankTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.GeneralRankTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.GeneralRankTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Progression and Economy, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Progression and Economy, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.MetaRootViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.MetaRootViews._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.MetaRootViews"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.PageSubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "pageId"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.PageSubModelPresenter.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.PageSubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Rank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Rank._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Rank"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getHasRewardsReceived", 
    "getRewards", 
    "getRewardsType", 
    "setHasRewardsReceived", 
    "setRewards"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.progression_item_base_model.ProgressionItemBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel.getHasRewardsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel.setHasRewardsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_ITEM_INDEX", 
    "_initialize", 
    "getInitialItemIndex", 
    "getItems", 
    "getItemsType", 
    "getQualificationModelType", 
    "onPreviewOpen", 
    "qualificationModel", 
    "setInitialItemIndex", 
    "setItems"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.meta_view.progression_base_model.ProgressionBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.getInitialItemIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.getItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.getQualificationModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.qualificationModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.setInitialItemIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_RankRewardsPage__bonusData", 
    "_RankRewardsPage__c11nService", 
    "_RankRewardsPage__comp7Controller", 
    "_RankRewardsPage__eventsCache", 
    "_RankRewardsPage__itemIndex", 
    "_RankRewardsPage__itemsCache", 
    "_RankRewardsPage__onEventsSyncCompleted", 
    "_RankRewardsPage__onPreviewOpen", 
    "_RankRewardsPage__onQualificationStateUpdated", 
    "_RankRewardsPage__onRankUpdated", 
    "_RankRewardsPage__onRanksConfigChanged", 
    "_RankRewardsPage__periodicQuests", 
    "_RankRewardsPage__rankQuests", 
    "_RankRewardsPage__setQualificationState", 
    "_RankRewardsPage__setRank", 
    "_RankRewardsPage__setRankRewards", 
    "_RankRewardsPage__setRanksData", 
    "_RankRewardsPage__setRewards", 
    "_RankRewardsPage__updateQuests", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "itemIndex", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__onEventsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__onPreviewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__onQualificationStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__onRankUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__onRanksConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__setQualificationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qualificationModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemModel, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__setRankRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemModel, division)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__setRanksData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemModel, bonusData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__updateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.itemIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.ranksConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.SixthRankTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.SixthRankTooltip._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.SixthRankTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.SixthRankTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.SixthRankTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_BonusData(bonus, tooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonus", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _BonusData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _BonusData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData.bonus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._DEFAULT_PREVIEW_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

uk:GB91_Super_Conqueror

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.getPreviewOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.getRankDivisions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rank, ranksConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.getStylePreviewVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.isComp7VisibleQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.makeVehicleTypeCompDescrByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.packRanksRewardsQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.parseComp7PeriodicQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Timers and Scheduling

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.parseComp7RanksQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.parseQuestsByDivision

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests, parser, questType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.setProgressionItemData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemModel, parentModel, rankIdx, ranksConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel - **INHERITS** -> comp7.gui.impl.gen.view_models.views.lobby.progression_item_base_model.ProgressionItemBaseModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel.getHasRewardsReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel.getRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel.setRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel.getRewardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsItemModel.setHasRewardsReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.SixthRankTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.SixthRankTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.SixthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.SixthRankTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.SixthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getGroups (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.prefetcher (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.questsProgress (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.isStarted (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.start (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getRentAction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getActions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getItemAction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.FifthRankTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.FifthRankTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.FifthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.FifthRankTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.FifthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData.bonus (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData.tooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData._make (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page._BonusData._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel - **INHERITS** -> comp7.gui.impl.gen.view_models.views.lobby.meta_view.progression_base_model.ProgressionBaseModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.getInitialItemIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.qualificationModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.getItemsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.getQualificationModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.setInitialItemIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsModel.setItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **INHERITS** -> comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__updateQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__setRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__onEventsSyncCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__setRankRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__onRanksConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__onQualificationStateUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__onPreviewOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__onRankUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__setRanksData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.itemIndex (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage._RankRewardsPage__setQualificationState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.RankRewardsPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.PageSubModelPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.PageSubModelPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.PageSubModelPresenter.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Rank - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Rank - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Rank._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.GeneralRankTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.GeneralRankTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.GeneralRankTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.GeneralRankTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.GeneralRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page - **IMPORTS** -> comp7.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.MetaRootViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.MetaRootViews - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.MetaRootViews._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Comp7QuestType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Comp7QuestType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Comp7QuestType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Comp7QuestType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)