# frontline.gui.hangar_presets.frontline_dynamic_gui_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.hangar_presets.frontline_dynamic_gui_provider
- **Objects:** 117
- **Updated:** 2026-12-02 10:59:08

## Objects

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/hangar_presets/frontline_dynamic_gui_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "DefaultHangarDynamicGuiProvider", 
    "DefaultPresetsGetter", 
    "EpicQuestFlagsGetter", 
    "FrontlineAmmunitionSetupView", 
    "FrontlineHangarDynamicGuiProvider", 
    "FrontlineHangarVehicleMenuHelper", 
    "FrontlineLobbyHeaderHelper", 
    "FrontlineMissionsGuiHelper", 
    "FrontlinePresetsGetter", 
    "IEpicBattleMetaGameController", 
    "QUEUE_TYPE", 
    "RandomVehiclePlaylistsGuiHelper", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_AUTO_SEARCH_HELPER", 
    "_VEHICLE_MENU_HELPER", 
    "_VEHICLE_PLAYLISTS_HELPER", 
    "getPresetsGetter"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._PRESETS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_AUTO_SEARCH_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_MENU_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultPresetsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_HANGAR_CONTROLS_HELPER", 
    "_QUEST_FLAGS_GETTER"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultPresetsGetter._HANGAR_CONTROLS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultPresetsGetter._QUEST_FLAGS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.EpicQuestFlagsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SUPPORTED_FLAGS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_FrontlineAmmunitionSetupView__epicController", 
    "_FrontlineAmmunitionSetupView__onEpicUpdated", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_removeListeners", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView._FrontlineAmmunitionSetupView__onEpicUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_MENU_HELPER", 
    "_VEHICLE_PLAYLISTS_HELPER"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider._PRESETS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider._VEHICLE_MENU_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarVehicleMenuHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getMenuEntries"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper.IHangarVehicleMenuHelper"
  ]
}

**Additional Topics:** Hangar and Garage, User Interface, Vehicles

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarVehicleMenuHelper.getMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarVehicleMenuHelper"
}

**Additional Topics:** Hangar and Garage, User Interface, Vehicles

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineLobbyHeaderHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDisabledFightTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineLobbyHeaderHelper._getDisabledFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineLobbyHeaderHelper"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_FrontlinePresetsGetter__epicController", 
    "_QUEST_FLAGS_GETTER", 
    "getAmmoSetupViewAlias", 
    "getHangarAlertBlock"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter._QUEST_FLAGS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter.getAmmoSetupViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter.getHangarAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.RandomVehiclePlaylistsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isPlaylistsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.RandomVehiclePlaylistsGuiHelper.isPlaylistsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.RandomVehiclePlaylistsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

## Relationships

- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView - **INHERITS** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView._FrontlineAmmunitionSetupView__onEpicUpdated (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView.createToolTipContent (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView._addListeners (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView._removeListeners (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineLobbyHeaderHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineLobbyHeaderHelper - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter._QUEST_FLAGS_GETTER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter.getAmmoSetupViewAlias (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarVehicleMenuHelper - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper.IHangarVehicleMenuHelper (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarVehicleMenuHelper - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarVehicleMenuHelper.getMenuEntries (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultPresetsGetter - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultPresetsGetter - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultPresetsGetter._QUEST_FLAGS_GETTER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultPresetsGetter - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultPresetsGetter._HANGAR_CONTROLS_HELPER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.EpicQuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider._VEHICLE_MENU_HELPER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider._PRESETS_GETTER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.RandomVehiclePlaylistsGuiHelper - **INHERITS** -> gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.RandomVehiclePlaylistsGuiHelper - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.RandomVehiclePlaylistsGuiHelper.isPlaylistsSupported (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_MENU_HELPER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_AUTO_SEARCH_HELPER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._PRESETS_GETTER (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)