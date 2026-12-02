# gui.shared.tooltips.contexts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.tooltips.contexts
- **Objects:** 350
- **Updated:** 2026-12-02 11:17:14

## Objects

### gui.shared.tooltips.contexts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/tooltips/contexts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 141, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "ArmorInspectorContext", 
    "AwardBattleBoosterContext", 
    "AwardContext", 
    "BadgeContext", 
    "BadgeParamsConfiguration", 
    "BaseHangarParamContext", 
    "BattleBoosterContext", 
    "BattleConsumableContext", 
    "BattlePassGiftTokenContext", 
    "BattleResultContext", 
    "BattleResultMarkOfMasteryContext", 
    "BattleResultMarksOnGunContext", 
    "BlueprintContext", 
    "BlueprintTypes", 
    "BoosterContext", 
    "BoosterInfoContext", 
    "BoosterStatsConfiguration", 
    "CarouselContext", 
    "ClanProfileFortBuildingContext", 
    "ClanReserveContext", 
    "CmpModulesWithVehicleContext", 
    "CmpParamContext", 
    "ContactContext", 
    "CrewBookContext", 
    "CrewSkinContext", 
    "CyberSportUnitContext", 
    "DB_ID_TO_RECORD", 
    "DefaultContext", 
    "DemountKitContext", 
    "DogTagInfoContext", 
    "EasyTankEquipParamContext", 
    "EmptyOptDeviceSlotContext", 
    "ExtendedAwardContext", 
    "FinalStatisticContext", 
    "FortPopoverDefResProgressContext", 
    "FortificationContext", 
    "GUI_ITEM_TYPE", 
    "HangarCardContext", 
    "HangarCarouselContext", 
    "HangarContext", 
    "HangarParamContext", 
    "HangarServerStatusContext", 
    "HangarSlotContext", 
    "HangarTutorialContext", 
    "IBattlePassController", 
    "IEventsCache", 
    "IGoodiesCache", 
    "IGuiItemsFactory", 
    "IHangarGuiController", 
    "IItemsCache", 
    "ILoadoutController", 
    "IOffersDataProvider", 
    "IRankedBattlesController", 
    "InventoryBattleBoosterContext", 
    "InventoryContext", 
    "ModuleContext", 
    "ModuleInfoContext", 
    "NO_BONUS_SIMPLIFIED_SCHEME", 
    "NationChangeHangarContext", 
    "NotRecruitedTankmanContext", 
    "PM_BRANCH", 
    "ParamTooltipType", 
    "ParamsConfiguration", 
    "PersonalMissionCampaignContext", 
    "PersonalMissionContext", 
    "PersonalMissionOperationContext", 
    "PersonalMissionOperationDisabledTooltipContext", 
    "PersonalMissionsPointsTooltipContext", 
    "PostProgressionParamContext", 
    "PotapovQuestsChainContext", 
    "PreviewContext", 
    "PreviewParamContext", 
    "ProfileContext", 
    "QuestContext", 
    "QuestsBoosterContext", 
    "R", 
    "RENT_TYPE_TO_DURATION", 
    "RankedRankContext", 
    "ReferralProgramBadgeContext", 
    "ReserveContext", 
    "SeniorityAwardContext", 
    "SessionStatsContext", 
    "SettingsMinimapContext", 
    "ShopAchievementContext", 
    "ShopBattleBoosterContext", 
    "ShopBoosterContext", 
    "ShopContext", 
    "ShopCustomizationContext", 
    "SquadRestrictionContext", 
    "StatsConfiguration", 
    "StatusConfiguration", 
    "TOOLTIP_COMPONENT", 
    "TankSetupParamContext", 
    "TankmanHangarContext", 
    "TechCustomizationContext", 
    "TechMainContext", 
    "TechTreeContext", 
    "ToolTipContext", 
    "VehCmpConfigurationContext", 
    "VehCmpConfigurationSlotContext", 
    "VehCmpModulesContext", 
    "VehicleAnnouncementContext", 
    "VehicleEliteBonusContext", 
    "VehicleHistoricalReferenceContext", 
    "WinbackDiscountContext", 
    "_CAPS", 
    "_getCmpInitialVehicle", 
    "_getCmpVehicle", 
    "absolute_import", 
    "backport", 
    "bonus_helper", 
    "cmp_helpers", 
    "constants", 
    "dependency", 
    "factories", 
    "first", 
    "g_cmpConfiguratorVehicle", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_easyTankEquipCopyVehicle", 
    "g_postProgressionVehicle", 
    "g_techTreeDP", 
    "getFragmentNationID", 
    "getFragmentType", 
    "getItemsSortKey", 
    "getOfferTokenByGift", 
    "gui", 
    "loadDossier", 
    "nations", 
    "params_helper", 
    "recruit_helper", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.ACHIEVEMENT_BLOCK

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

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.shared.tooltips.contexts.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.tooltips.contexts.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.tooltips.contexts.AwardContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "buildItem", 
    "getParams", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "getStatusConfiguration", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.DefaultContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.AwardContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.AwardContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.AwardContext.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.AwardContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.AwardContext.getParamsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.AwardContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.AwardContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.AwardContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.AwardContext.getStatusConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.AwardContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.BaseHangarParamContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "buildItem", 
    "getBonusExtractor", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.BaseHangarParamContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BaseHangarParamContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.BaseHangarParamContext.getBonusExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonuses, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BaseHangarParamContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.BaseHangarParamContext.getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BaseHangarParamContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.BattlePassGiftTokenContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattlePassGiftTokenContext__battlePassController", 
    "_BattlePassGiftTokenContext__hasOffer", 
    "_BattlePassGiftTokenContext__offersProvider", 
    "buildItem", 
    "getParams"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.tooltips.contexts.BattlePassGiftTokenContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BattlePassGiftTokenContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.tooltips.contexts.BattlePassGiftTokenContext.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BattlePassGiftTokenContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.tooltips.contexts.BattleResultContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleResultContext__itemsCache", 
    "buildItem", 
    "getParamsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ProfileContext"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.tooltips.contexts.BattleResultContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BattleResultContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.tooltips.contexts.BattleResultContext.getParamsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BattleResultContext"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Localization and Text

### gui.shared.tooltips.contexts.BattleResultMarkOfMasteryContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BattleResultContext"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.tooltips.contexts.BattleResultMarkOfMasteryContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BattleResultMarkOfMasteryContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.tooltips.contexts.BlueprintContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BlueprintContext__itemsCache", 
    "buildItem", 
    "getAllianceNationFragmentsData", 
    "getBlueprintLayout", 
    "getDiscountValues", 
    "getFragmentConvertData", 
    "getFragmentData", 
    "getFragmentDiscounts", 
    "getUniversalCount", 
    "getVehicleBlueprintData"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.BlueprintContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.BlueprintContext.getAllianceNationFragmentsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.BlueprintContext.getBlueprintLayout

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.BlueprintContext.getDiscountValues

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.BlueprintContext.getFragmentConvertData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.BlueprintContext.getFragmentData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.BlueprintContext.getFragmentDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.BlueprintContext.getUniversalCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.BlueprintContext.getVehicleBlueprintData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.BlueprintTypes

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.BoosterContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BoosterInfoContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.BoosterContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.BoosterContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.BoosterStatsConfiguration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "activateInfo", 
    "activeState", 
    "buyPrice", 
    "dueDate", 
    "effectTime", 
    "inventoryCount", 
    "quests"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.CarouselContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "buildItem", 
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.InventoryContext"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.CarouselContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.CarouselContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.CarouselContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.CarouselContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.CarouselContext.getStatusConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.CarouselContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.ClanProfileFortBuildingContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.shared.tooltips.contexts.ClanReserveContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildItem", 
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BoosterInfoContext"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.shared.tooltips.contexts.ClanReserveContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ClanReserveContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.shared.tooltips.contexts.ClanReserveContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ClanReserveContext"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, User Interface, Localization and Text

### gui.shared.tooltips.contexts.CrewBookContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildItem", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Localization and Text

### gui.shared.tooltips.contexts.CrewBookContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bookCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.CrewBookContext"
}

**Additional Topics:** Crew and Skills, User Interface, Localization and Text

### gui.shared.tooltips.contexts.CyberSportUnitContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.DemountKitContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_goodiesCache", 
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.DemountKitContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, demountKitID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.DemountKitContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.DogTagInfoContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.EasyTankEquipParamContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "buildItem", 
    "getBonusExtractor", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarParamContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.EasyTankEquipParamContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.EasyTankEquipParamContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.EasyTankEquipParamContext.getBonusExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonuses, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.EasyTankEquipParamContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.EasyTankEquipParamContext.getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.EasyTankEquipParamContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EmptyOptDeviceSlotContext__getVehicle", 
    "buildItem", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext._EmptyOptDeviceSlotContext__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext.getStatusConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.FinalStatisticContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** Statistics and Analytics, User Interface, Localization and Text

### gui.shared.tooltips.contexts.FortificationContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.HangarCardContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.HangarCardContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.HangarCardContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.HangarCardContext.getStatusConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.HangarCardContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.HangarParamContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildItem", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BaseHangarParamContext"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.HangarParamContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.HangarParamContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.HangarParamContext.getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.HangarParamContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.HangarServerStatusContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.HangarTutorialContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.shared.tooltips.contexts.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.shared.tooltips.contexts.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.contexts.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.contexts.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.shared.tooltips.contexts.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Progression and Economy

### gui.shared.tooltips.contexts.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IGoodiesCache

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

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.ILoadoutController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clearInteractor", 
    "interactor", 
    "onInteractorUpdated", 
    "onResetItem", 
    "onSlotSelected", 
    "onSpecializationSelect", 
    "onUpdateFromItem", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.ILoadoutController.clearInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ILoadoutController"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.ILoadoutController.interactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.ILoadoutController"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.ILoadoutController.setInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ILoadoutController"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.shared.tooltips.contexts.IOffersDataProvider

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

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** File System and Packages, User Interface, Localization and Text, Resources and Configuration

### gui.shared.tooltips.contexts.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.InventoryBattleBoosterContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BattleBoosterContext"
  ]
}

### gui.shared.tooltips.contexts.InventoryBattleBoosterContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.InventoryBattleBoosterContext"
}

**Additional Topics:** Resources and Configuration

### gui.shared.tooltips.contexts.InventoryBattleBoosterContext.getStatusConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.InventoryBattleBoosterContext"
}

**Additional Topics:** Resources and Configuration

### gui.shared.tooltips.contexts.InventoryContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "buildItem", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.InventoryContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.InventoryContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.InventoryContext.getParamsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.InventoryContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.InventoryContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.InventoryContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.ModuleInfoContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "buildItem", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "getStatusConfiguration", 
    "itemsCache", 
    "itemsFactory"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.ModuleInfoContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ModuleInfoContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.ModuleInfoContext.getParamsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ModuleInfoContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.ModuleInfoContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ModuleInfoContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.ModuleInfoContext.getStatusConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ModuleInfoContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.NotRecruitedTankmanContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.NotRecruitedTankmanContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, recruitID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.NotRecruitedTankmanContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.ParamTooltipType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CUSTOM_SIMPLE", 
    "PM3_POINTS", 
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.ParamTooltipType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ParamTooltipType"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.ParamsConfiguration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "arenaType", 
    "checkAchievementExistence", 
    "colorless", 
    "crew", 
    "devices", 
    "dossier", 
    "dossierType", 
    "eqs", 
    "externalCrewParam", 
    "historicalBattleID", 
    "isCurrentUserDossier", 
    "params", 
    "showBasic", 
    "showBasicIsUsedinCalculations", 
    "showNormalizationAngle", 
    "showPenetrationLoss", 
    "showReboundAngle", 
    "showScreensArmorMultiplier", 
    "simplifiedOnly", 
    "vehicle", 
    "vehicleLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.PersonalMissionCampaignContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_eventsCache", 
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.contexts.PersonalMissionCampaignContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, campaignID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.PersonalMissionCampaignContext"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.contexts.PersonalMissionOperationContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_eventsCache", 
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.contexts.PersonalMissionOperationContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tileID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.PersonalMissionOperationContext"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.contexts.PersonalMissionOperationDisabledTooltipContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getParams"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.contexts.PersonalMissionOperationDisabledTooltipContext.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.PersonalMissionOperationDisabledTooltipContext"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.contexts.PersonalMissionsPointsTooltipContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getParams"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** Missions and Objectives, User Interface, Localization and Text

### gui.shared.tooltips.contexts.PersonalMissionsPointsTooltipContext.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.PersonalMissionsPointsTooltipContext"
}

**Additional Topics:** Missions and Objectives, User Interface, Localization and Text

### gui.shared.tooltips.contexts.PotapovQuestsChainContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.PotapovQuestsChainContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tileID, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.PotapovQuestsChainContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.ProfileContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildItem", 
    "getParamsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.ProfileContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ProfileContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.ProfileContext.getParamsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ProfileContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.QuestContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildItem", 
    "eventsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.QuestContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.QuestContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.QuestsBoosterContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BoosterInfoContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.QuestsBoosterContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.QuestsBoosterContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Missions and Objectives

### gui.shared.tooltips.contexts.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Localization and Text, Resources and Configuration

### gui.shared.tooltips.contexts.ReferralProgramBadgeContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getParamsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BadgeContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.ReferralProgramBadgeContext.getParamsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ReferralProgramBadgeContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.ReserveContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildItem", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.ReserveContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ReserveContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.SessionStatsContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildItem", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.SessionStatsContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.SessionStatsContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.SettingsMinimapContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Battle Interface and HUD, Localization and Text, Resources and Configuration

### gui.shared.tooltips.contexts.ShopBattleBoosterContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.AwardBattleBoosterContext"
  ]
}

### gui.shared.tooltips.contexts.ShopBattleBoosterContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ShopBattleBoosterContext"
}

**Additional Topics:** Resources and Configuration

### gui.shared.tooltips.contexts.ShopCustomizationContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.TechCustomizationContext"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### gui.shared.tooltips.contexts.ShopCustomizationContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.ShopCustomizationContext"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.tooltips.contexts.SquadRestrictionContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.StatsConfiguration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "buyPrice", 
    "dailyXP", 
    "futureRentals", 
    "inventoryCount", 
    "isAwardWindow", 
    "isStaticInfoOnly", 
    "minRentPrice", 
    "node", 
    "rentals", 
    "restorePrice", 
    "sellPrice", 
    "showBonus", 
    "showCompatibles", 
    "showEarnCrystals", 
    "showFreeXpReserve", 
    "showRankedBonusBattle", 
    "slotIdx", 
    "unlockPrice", 
    "vehicle", 
    "vehiclesCount", 
    "withSlots", 
    "xp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.TankSetupParamContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_TankSetupParamContext__getItem", 
    "_TankSetupParamContext__loadoutController", 
    "buildItem", 
    "getBonusExtractor", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarParamContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.TankSetupParamContext._TankSetupParamContext__getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.TankSetupParamContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.TankSetupParamContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.TankSetupParamContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.TankSetupParamContext.getBonusExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonuses, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.TankSetupParamContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.TankSetupParamContext.getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.TankSetupParamContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.TechMainContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "buildItem", 
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.TechMainContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.TechMainContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.TechMainContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.TechMainContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.TechMainContext.getStatusConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.TechMainContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.VehCmpConfigurationContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "buildItem", 
    "getStatsConfiguration", 
    "getStatusConfiguration", 
    "getVehicle"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.VehCmpConfigurationContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpConfigurationContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.VehCmpConfigurationContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpConfigurationContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.VehCmpConfigurationContext.getStatusConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpConfigurationContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.VehCmpConfigurationContext.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpConfigurationContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.VehCmpConfigurationContext"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext.getStatusConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.VehCmpModulesContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildItem", 
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.TechTreeContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.VehCmpModulesContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node, parentCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpModulesContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.VehCmpModulesContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpModulesContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.VehCmpModulesContext.getStatusConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpModulesContext"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, XML and Game Configuration

### gui.shared.tooltips.contexts.VehicleAnnouncementContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.VehicleAnnouncementContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.VehicleAnnouncementContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.VehicleEliteBonusContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.VehicleEliteBonusContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.VehicleEliteBonusContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.VehicleHistoricalReferenceContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.VehicleHistoricalReferenceContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.VehicleHistoricalReferenceContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.WinbackDiscountContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildItem", 
    "getParams"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ExtendedAwardContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.WinbackDiscountContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.WinbackDiscountContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.WinbackDiscountContext.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.contexts.WinbackDiscountContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts._getCmpInitialVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.contexts.getFragmentNationID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.contexts.getOfferTokenByGift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.shared.tooltips.contexts.loadDossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dumpData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- gui.shared.tooltips.contexts.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isPaused (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getState (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isActive (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isBought (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.isVisible (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.shared.tooltips.contexts.SettingsMinimapContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehicleHistoricalReferenceContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehicleHistoricalReferenceContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.VehicleHistoricalReferenceContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarCardContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarCardContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarCardContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarCardContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarCardContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleResultContext - **INHERITS** -> gui.shared.tooltips.contexts.ProfileContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BattleResultContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BattleResultContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleResultContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BattleResultContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.EasyTankEquipParamContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarParamContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.EasyTankEquipParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.EasyTankEquipParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.EasyTankEquipParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.EasyTankEquipParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.EasyTankEquipParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.EasyTankEquipParamContext.getBonusExtractor (Runtime class dictionary)
- gui.shared.tooltips.contexts.ParamsConfiguration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.BoosterStatsConfiguration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarTutorialContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ParamTooltipType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.tooltips.contexts.ParamTooltipType - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ParamTooltipType._member_type_ (Runtime class dictionary)
- gui.shared.tooltips.contexts - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.shared.tooltips.contexts.TankSetupParamContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarParamContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.TankSetupParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TankSetupParamContext._TankSetupParamContext__getItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.TankSetupParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TankSetupParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.TankSetupParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TankSetupParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.TankSetupParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TankSetupParamContext.getBonusExtractor (Runtime class dictionary)
- gui.shared.tooltips.contexts.CyberSportUnitContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.AwardContext - **INHERITS** -> gui.shared.tooltips.contexts.DefaultContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.AwardContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.AwardContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.AwardContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.AwardContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.AwardContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.AwardContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.AwardContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.AwardContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.AwardContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.AwardContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattlePassGiftTokenContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BattlePassGiftTokenContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BattlePassGiftTokenContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattlePassGiftTokenContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BattlePassGiftTokenContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.PersonalMissionsPointsTooltipContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PersonalMissionsPointsTooltipContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.PersonalMissionsPointsTooltipContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.PersonalMissionOperationDisabledTooltipContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PersonalMissionOperationDisabledTooltipContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.PersonalMissionOperationDisabledTooltipContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.start (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.stop (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.init (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.clear (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.update (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.fini (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.clear (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.init (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.shared.tooltips.contexts.BoosterContext - **INHERITS** -> gui.shared.tooltips.contexts.BoosterInfoContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BoosterContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext._EmptyOptDeviceSlotContext__getVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.InventoryContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.InventoryContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.InventoryContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.InventoryContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.InventoryContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.InventoryContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.InventoryContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.CrewBookContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.CrewBookContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.CrewBookContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ShopCustomizationContext - **INHERITS** -> gui.shared.tooltips.contexts.TechCustomizationContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ShopCustomizationContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ShopCustomizationContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.InventoryBattleBoosterContext - **INHERITS** -> gui.shared.tooltips.contexts.BattleBoosterContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.InventoryBattleBoosterContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.InventoryBattleBoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.InventoryBattleBoosterContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.InventoryBattleBoosterContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.FortificationContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.tooltips.contexts.HangarParamContext - **INHERITS** -> gui.shared.tooltips.contexts.BaseHangarParamContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpModulesContext - **INHERITS** -> gui.shared.tooltips.contexts.TechTreeContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehCmpModulesContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.VehCmpModulesContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpModulesContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.VehCmpModulesContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpModulesContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.VehCmpModulesContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehicleEliteBonusContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehicleEliteBonusContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.VehicleEliteBonusContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ClanReserveContext - **INHERITS** -> gui.shared.tooltips.contexts.BoosterInfoContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ClanReserveContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ClanReserveContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ClanReserveContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ClanReserveContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.stop (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.update (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.fini (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.init (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.start (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.shared.tooltips.contexts.PersonalMissionOperationContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PersonalMissionOperationContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.PersonalMissionOperationContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts - **IMPORTS** -> gui.shared.items_parameters.bonus_helper (Runtime module namespace reference)
- gui.shared.tooltips.contexts.VehCmpConfigurationContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehCmpConfigurationContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.VehCmpConfigurationContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpConfigurationContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.VehCmpConfigurationContext.getVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpConfigurationContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.VehCmpConfigurationContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpConfigurationContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.VehCmpConfigurationContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext - **INHERITS** -> gui.shared.tooltips.contexts.VehCmpConfigurationContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.shared.tooltips.contexts - **IMPORTS** -> gui.shared.gui_items.dossier.factories (Runtime module namespace reference)
- gui.shared.tooltips.contexts.QuestsBoosterContext - **INHERITS** -> gui.shared.tooltips.contexts.BoosterInfoContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.QuestsBoosterContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.QuestsBoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.WinbackDiscountContext - **INHERITS** -> gui.shared.tooltips.contexts.ExtendedAwardContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.WinbackDiscountContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.WinbackDiscountContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.WinbackDiscountContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.WinbackDiscountContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarServerStatusContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehicleAnnouncementContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehicleAnnouncementContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.VehicleAnnouncementContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.PersonalMissionCampaignContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PersonalMissionCampaignContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.PersonalMissionCampaignContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BaseHangarParamContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BaseHangarParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BaseHangarParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BaseHangarParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BaseHangarParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.BaseHangarParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BaseHangarParamContext.getBonusExtractor (Runtime class dictionary)
- gui.shared.tooltips.contexts.ReserveContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ReserveContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ReserveContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.DemountKitContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.DemountKitContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.DemountKitContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.contexts - **IMPORTS** -> gui (Runtime module namespace reference)
- gui.shared.tooltips.contexts.NotRecruitedTankmanContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.NotRecruitedTankmanContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.NotRecruitedTankmanContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ModuleInfoContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ModuleInfoContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ModuleInfoContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ModuleInfoContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ModuleInfoContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ModuleInfoContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ModuleInfoContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ModuleInfoContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ModuleInfoContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.shared.tooltips.contexts.ILoadoutController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.contexts.ILoadoutController - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.ILoadoutController.interactor (Runtime property descriptor)
- gui.shared.tooltips.contexts.ILoadoutController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ILoadoutController.setInteractor (Runtime class dictionary)
- gui.shared.tooltips.contexts.ILoadoutController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ILoadoutController.clearInteractor (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechMainContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.TechMainContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TechMainContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechMainContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TechMainContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechMainContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TechMainContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BlueprintContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BlueprintContext.getFragmentData (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BlueprintContext.getDiscountValues (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BlueprintContext.getFragmentConvertData (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BlueprintContext.getVehicleBlueprintData (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BlueprintContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BlueprintContext.getUniversalCount (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BlueprintContext.getBlueprintLayout (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BlueprintContext.getAllianceNationFragmentsData (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BlueprintContext.getFragmentDiscounts (Runtime class dictionary)
- gui.shared.tooltips.contexts.QuestContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.QuestContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.QuestContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleResultMarkOfMasteryContext - **INHERITS** -> gui.shared.tooltips.contexts.BattleResultContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BattleResultMarkOfMasteryContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BattleResultMarkOfMasteryContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ProfileContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ProfileContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ProfileContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ProfileContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ProfileContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.DogTagInfoContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.FinalStatisticContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ClanProfileFortBuildingContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts - **IMPORTS** -> gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.shared.tooltips.contexts.ReferralProgramBadgeContext - **INHERITS** -> gui.shared.tooltips.contexts.BadgeContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ReferralProgramBadgeContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ReferralProgramBadgeContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.PotapovQuestsChainContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PotapovQuestsChainContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.PotapovQuestsChainContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.contexts.ShopBattleBoosterContext - **INHERITS** -> gui.shared.tooltips.contexts.AwardBattleBoosterContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ShopBattleBoosterContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ShopBattleBoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.CarouselContext - **INHERITS** -> gui.shared.tooltips.contexts.InventoryContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.CarouselContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.CarouselContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.CarouselContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.CarouselContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.CarouselContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.CarouselContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.SessionStatsContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.SessionStatsContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.SessionStatsContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.SquadRestrictionContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.StatsConfiguration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.shared.tooltips.contexts.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.contexts.IHangarGuiController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.shared.tooltips.contexts.IHangarGuiController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.shared.tooltips.contexts.IHangarGuiController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.shared.tooltips.contexts.IHangarGuiController - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.IHangarGuiController.sfController (Runtime property descriptor)
- gui.shared.tooltips.contexts.IHangarGuiController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.shared.tooltips.contexts.IHangarGuiController - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.shared.tooltips.contexts.IHangarGuiController - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.shared.tooltips.contexts.ContactContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.TechTreeContext - **INHERITS** -> gui.shared.tooltips.contexts.DefaultContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.TechTreeContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TechTreeContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechTreeContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TechTreeContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechTreeContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TechTreeContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechTreeContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TechTreeContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ToolTipContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.ToolTipContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ToolTipContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.ToolTipContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ToolTipContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ToolTipContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ToolTipContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ToolTipContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ToolTipContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ToolTipContext - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.ToolTipContext.fieldsToExclude (Runtime property descriptor)
- gui.shared.tooltips.contexts.ToolTipContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ToolTipContext.getComponent (Runtime class dictionary)
- gui.shared.tooltips.contexts.ToolTipContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ToolTipContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.PostProgressionParamContext - **INHERITS** -> gui.shared.tooltips.contexts.TankSetupParamContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PostProgressionParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.PostProgressionParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.PostProgressionParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.PostProgressionParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.PostProgressionParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.PostProgressionParamContext.getBonusExtractor (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarSlotContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarSlotContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarSlotContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarSlotContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarSlotContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ArmorInspectorContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ArmorInspectorContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ArmorInspectorContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ArmorInspectorContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ArmorInspectorContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ArmorInspectorContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ArmorInspectorContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.SeniorityAwardContext - **INHERITS** -> gui.shared.tooltips.contexts.ExtendedAwardContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.AwardBattleBoosterContext - **INHERITS** -> gui.shared.tooltips.contexts.InventoryBattleBoosterContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.AwardBattleBoosterContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.AwardBattleBoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.AwardBattleBoosterContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.AwardBattleBoosterContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.PreviewContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PreviewContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.PreviewContext.getVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleResultMarksOnGunContext - **INHERITS** -> gui.shared.tooltips.contexts.BattleResultContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BattleResultMarksOnGunContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BattleResultMarksOnGunContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.PreviewParamContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarParamContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PreviewParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.PreviewParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.PreviewParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.PreviewParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.BoosterInfoContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BoosterInfoContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BoosterInfoContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.BoosterInfoContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BoosterInfoContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.RankedRankContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.RankedRankContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.RankedRankContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ShopAchievementContext - **INHERITS** -> gui.shared.tooltips.contexts.BattleResultContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ShopAchievementContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ShopAchievementContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ExtendedAwardContext - **INHERITS** -> gui.shared.tooltips.contexts.AwardContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ExtendedAwardContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ExtendedAwardContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.ExtendedAwardContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ExtendedAwardContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ExtendedAwardContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ExtendedAwardContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ExtendedAwardContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ExtendedAwardContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.shared.tooltips.contexts.CmpModulesWithVehicleContext - **INHERITS** -> gui.shared.tooltips.contexts.VehCmpModulesContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.CmpModulesWithVehicleContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.CmpModulesWithVehicleContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ShopBoosterContext - **INHERITS** -> gui.shared.tooltips.contexts.BoosterInfoContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ShopBoosterContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ShopBoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.contexts.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechCustomizationContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.TechCustomizationContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TechCustomizationContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechCustomizationContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TechCustomizationContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.DefaultContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.DefaultContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.DefaultContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.DefaultContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.DefaultContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.DefaultContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.DefaultContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.DefaultContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.DefaultContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.StatusConfiguration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.tooltips.contexts._CAPS - **DECLARES_METHOD** -> gui.shared.tooltips.contexts._CAPS.init (Runtime class dictionary)
- gui.shared.tooltips.contexts._CAPS - **DECLARES_METHOD** -> gui.shared.tooltips.contexts._CAPS.checkAny (Runtime class dictionary)
- gui.shared.tooltips.contexts._CAPS - **DECLARES_METHOD** -> gui.shared.tooltips.contexts._CAPS.get (Runtime class dictionary)
- gui.shared.tooltips.contexts._CAPS - **DECLARES_METHOD** -> gui.shared.tooltips.contexts._CAPS.check (Runtime class dictionary)
- gui.shared.tooltips.contexts._CAPS - **DECLARES_METHOD** -> gui.shared.tooltips.contexts._CAPS.checkAll (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleConsumableContext - **INHERITS** -> gui.shared.tooltips.contexts.FortificationContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BattleConsumableContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BattleConsumableContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.shared.tooltips.contexts.BadgeContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BadgeContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BadgeContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BadgeContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BadgeContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.NationChangeHangarContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.NationChangeHangarContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.NationChangeHangarContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.NationChangeHangarContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.NationChangeHangarContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.shared.tooltips.contexts.BattleBoosterContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BattleBoosterContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BattleBoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleBoosterContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.BattleBoosterContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.shared.tooltips.contexts.TOOLTIP_COMPONENT - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.contexts.FortPopoverDefResProgressContext - **INHERITS** -> gui.shared.tooltips.contexts.FortificationContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.CmpParamContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarParamContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.CmpParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.CmpParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.CmpParamContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.CmpParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.ShopContext - **INHERITS** -> gui.shared.tooltips.contexts.AwardContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ShopContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ShopContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.contexts.ModuleContext - **INHERITS** -> gui.shared.tooltips.contexts.TechTreeContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ModuleContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.ModuleContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.PersonalMissionContext - **INHERITS** -> gui.shared.tooltips.contexts.QuestContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PersonalMissionContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.PersonalMissionContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.TankmanHangarContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.TankmanHangarContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.TankmanHangarContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BadgeParamsConfiguration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.tooltips.contexts.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.contexts.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.IItemsCache.items (Runtime property descriptor)
- gui.shared.tooltips.contexts.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.contexts.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.tooltips.contexts.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IItemsCache.update (Runtime class dictionary)
- gui.shared.tooltips.contexts.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IItemsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.contexts.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IItemsCache.init (Runtime class dictionary)
- gui.shared.tooltips.contexts.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.tooltips.contexts.CrewSkinContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.CrewSkinContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.CrewSkinContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarContext.getVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarCarouselContext - **INHERITS** -> gui.shared.tooltips.contexts.CarouselContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarCarouselContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarCarouselContext._HangarCarouselContext__applyRankedStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarCarouselContext - **DECLARES_METHOD** -> gui.shared.tooltips.contexts.HangarCarouselContext.getStatsConfiguration (Runtime class dictionary)