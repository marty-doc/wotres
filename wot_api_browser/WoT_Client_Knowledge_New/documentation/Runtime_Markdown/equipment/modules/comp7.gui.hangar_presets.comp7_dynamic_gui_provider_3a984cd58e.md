# comp7.gui.hangar_presets.comp7_dynamic_gui_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.hangar_presets.comp7_dynamic_gui_provider
- **Objects:** 102
- **Updated:** 2026-12-02 10:58:04

## Objects

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/hangar_presets/comp7_dynamic_gui_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleModifiers", 
    "Comp7HangarDynamicGuiProvider", 
    "Comp7LobbyHeaderHelper", 
    "Comp7MissionsGuiHelper", 
    "DefaultHangarDynamicGuiProvider", 
    "IComp7Controller", 
    "QUEUE_TYPE", 
    "absolute_import", 
    "dependency", 
    "getComp7BattleModifiers"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.ARENA_BONUS_TYPE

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

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._BattleModifiers__makeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Resources and Configuration

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.clearConstantsModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.clearVehicleModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.descr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.domain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getConstantsModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getConstantsOriginal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getVehicleModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getVsePlansByAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.haveDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, domain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.haveScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.id

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.retrieveDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.scope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_Comp7HangarDynamicGuiProvider__comp7Controller", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_QUEUE_TYPE", 
    "getBattleModifiers"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider.getBattleModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7LobbyHeaderHelper__comp7Controller", 
    "_Comp7LobbyHeaderHelper__platoonController", 
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData", 
    "getFooterType", 
    "getHeaderType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper._getDisabledFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper._getOutSquadTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper.getFooterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper.getHeaderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper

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

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider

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

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._PRESETS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_AUTO_SEARCH_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_MENU_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller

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

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Resources and Configuration

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Social Features and Communication

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.QUEUE_TYPE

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

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.getComp7BattleModifiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

## Relationships

- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper.getFooterType (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **INHERITS** -> battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.get (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.domain (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._initFromConfig (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getConstantsModification (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getVehicleModification (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.retrieveDescr (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.id (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.haveScope (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.descr (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._initFromDescr (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.haveDomain (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.scope (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_MENU_HELPER (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_AUTO_SEARCH_HELPER (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._PRESETS_GETTER (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)