# gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel
- **Objects:** 128
- **Updated:** 2026-12-02 11:01:27

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ActionsFactory", 
    "BonusCapsConst", 
    "Configs", 
    "GUI_ITEM_TYPE", 
    "HangarCarouselDataProvider", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRestoreController", 
    "STORAGE_CONSTANTS", 
    "TANK_CAROUSEL_FILTER", 
    "TankCarousel", 
    "TankCarouselMeta", 
    "VIEW_ALIAS", 
    "_removeFilterByNames", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "getButtonsAssetPath", 
    "getFilterSetupContexts", 
    "server_settings", 
    "settings_constants", 
    "showStorage", 
    "showTechTree", 
    "showTelecomRentalPage"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.BonusCapsConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ADD", 
    "CONFIG_NAME", 
    "OVERRIDE", 
    "REMOVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.Configs"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.GUI_ITEM_TYPE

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

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_HangarCarouselDataProvider__hangarGuiCtrl", 
    "_buildFrontSupplyItems", 
    "_buildRentPromitionVehicleItems", 
    "_buildSupplyItems", 
    "_buildTelecomRentalVehicleItems", 
    "_buildVehicle", 
    "_buildVehicleItems", 
    "_dispose", 
    "_getAdditionalItemsIndexes", 
    "_getFrontAdditionalItemsIndexes", 
    "_getFrontIndices", 
    "_getSupplyIndices", 
    "_isSuitableForQueue", 
    "_isTelecomRentalsEnabled", 
    "_lobbyContext", 
    "_onTelecomPendingRentChanged", 
    "_onTelecomRentalsChanged", 
    "_populate", 
    "_setBaseCriteria", 
    "_updateDynamicFilters", 
    "clear", 
    "collection", 
    "getCurrentVehiclesCount", 
    "getHiddenDynamicFilters", 
    "updateDynamicFilters", 
    "updateSupplies"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._buildFrontSupplyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._buildRentPromitionVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._buildSupplyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._buildTelecomRentalVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._buildVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._getAdditionalItemsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._getFrontAdditionalItemsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._getFrontIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._getSupplyIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._isSuitableForQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._isTelecomRentalsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._onTelecomPendingRentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._onTelecomRentalsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._setBaseCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._updateDynamicFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider.getCurrentVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider.getHiddenDynamicFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider.updateDynamicFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider.updateSupplies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache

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

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController.getMaxTankmenBufferLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController.getTankmenBeingDeleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController.getTankmenDeletedBySelling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.STORAGE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TANK_CAROUSEL_FILTER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 91, 
  "attribute_names": [
    "CHECKBOX_INVENTORY", 
    "INFOTIP_COUNTER", 
    "INFOTIP_EVENT", 
    "INFOTIP_HEADER_DESCRIPTION", 
    "INFOTIP_HEADER_TITLE", 
    "INFOTIP_LEVELS", 
    "INFOTIP_NATIONS", 
    "INFOTIP_ONLY", 
    "INFOTIP_ONLY_ELITE", 
    "INFOTIP_ONLY_FAVORITE", 
    "INFOTIP_ONLY_PREMIUM", 
    "INFOTIP_RENT", 
    "INFOTIP_SEARCHNAMEVEHICLE", 
    "INFOTIP_VEHICLETYPES", 
    "POPOVER_CHECKBOX_BATTLEROYALE", 
    "POPOVER_CHECKBOX_ELITE", 
    "POPOVER_CHECKBOX_EVENT", 
    "POPOVER_CHECKBOX_FAVORITE", 
    "POPOVER_CHECKBOX_PREMIUM", 
    "POPOVER_CHECKBOX_RENTED", 
    "POPOVER_CHECKBOX_UNLOCK_AVAILABLE", 
    "POPOVER_COUNTER", 
    "POPOVER_LABEL_CUSTOMIZATION", 
    "POPOVER_LABEL_HIDDEN", 
    "POPOVER_LABEL_LEVELS", 
    "POPOVER_LABEL_NATIONS", 
    "POPOVER_LABEL_PROGRESSIONS", 
    "POPOVER_LABEL_ROLES_AT_SPG", 
    "POPOVER_LABEL_ROLES_ENUM", 
    "POPOVER_LABEL_ROLES_HEAVYTANK", 
    "POPOVER_LABEL_ROLES_LIGHTTANK", 
    "POPOVER_LABEL_ROLES_MEDIUMTANK", 
    "POPOVER_LABEL_SEARCHNAMEVEHICLE", 
    "POPOVER_LABEL_SPECIALS", 
    "POPOVER_LABEL_VEHICLEROLE", 
    "POPOVER_LABEL_VEHICLETYPES", 
    "POPOVER_TITLE", 
    "TOOLTIP_BATTLEROYALE_BODY", 
    "TOOLTIP_BATTLEROYALE_HEADER", 
    "TOOLTIP_BONUS_BODY", 
    "TOOLTIP_BONUS_HEADER", 
    "TOOLTIP_BROKEN_BODY", 
    "TOOLTIP_BROKEN_HEADER", 
    "TOOLTIP_CLANRENTED_BODY", 
    "TOOLTIP_CLANRENTED_HEADER", 
    "TOOLTIP_CRYSTALS_BODY", 
    "TOOLTIP_CRYSTALS_HEADER", 
    "TOOLTIP_CUSTOMIZATION_CANINSTALLATTACHMENTS_BODY", 
    "TOOLTIP_CUSTOMIZATION_OWN3DSTYLE_BODY", 
    "TOOLTIP_ELITE_BODY", 
    "TOOLTIP_ELITE_HEADER", 
    "TOOLTIP_EVENT_BODY", 
    "TOOLTIP_EVENT_HEADER", 
    "TOOLTIP_FAVORITE_BODY", 
    "TOOLTIP_FAVORITE_HEADER", 
    "TOOLTIP_FREEXPRESERVE_BODY", 
    "TOOLTIP_FREEXPRESERVE_HEADER", 
    "TOOLTIP_GAMEMODE_BODY", 
    "TOOLTIP_GAMEMODE_HEADER", 
    "TOOLTIP_IGR_BODY", 
    "TOOLTIP_IGR_HEADER", 
    "TOOLTIP_INVENTORY", 
    "TOOLTIP_INVENTORY_BODY", 
    "TOOLTIP_INVENTORY_HEADER", 
    "TOOLTIP_ISCOMMONPROGRESSION_BODY", 
    "TOOLTIP_ISCOMMONPROGRESSION_HEADER", 
    "TOOLTIP_ISCOMPETITIVEPROGRESSION_BODY", 
    "TOOLTIP_ISCOMPETITIVEPROGRESSION_HEADER", 
    "TOOLTIP_NATIONS_BODY", 
    "TOOLTIP_PARAMS", 
    "TOOLTIP_PARAMS_BODY", 
    "TOOLTIP_PARAMS_HEADER", 
    "TOOLTIP_PREMIUM_BODY", 
    "TOOLTIP_PREMIUM_HEADER", 
    "TOOLTIP_RANKED_BODY", 
    "TOOLTIP_RANKED_HEADER", 
    "TOOLTIP_RENTED_BODY", 
    "TOOLTIP_RENTED_HEADER", 
    "TOOLTIP_ROLE_BODY", 
    "TOOLTIP_RTSBATTLES_BODY", 
    "TOOLTIP_RTSBATTLES_HEADER", 
    "TOOLTIP_SEARCHINPUT_BODY", 
    "TOOLTIP_SEARCHINPUT_HEADER", 
    "TOOLTIP_TOGGLESWITCHCAROUSEL_BODY", 
    "TOOLTIP_TOGGLESWITCHCAROUSEL_HEADER", 
    "TOOLTIP_VEHICLETYPES_BODY", 
    "getRolesLabel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TANK_CAROUSEL_FILTER.getRolesLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TANK_CAROUSEL_FILTER"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_TankCarousel__onFittingUpdate", 
    "_TankCarousel__onInventoryUpdate", 
    "_TankCarousel__onServerSettingChanged", 
    "_TankCarousel__onViewLoaded", 
    "_dispose", 
    "_getFilters", 
    "_getFiltersPopoverAlias", 
    "_getFiltersVisible", 
    "_getInitialFilterVO", 
    "_onCarouselSettingsChange", 
    "_onServerSettingChanged", 
    "_populate", 
    "_updateDynamicFilters", 
    "buyRentPromotion", 
    "buySlot", 
    "buyTank", 
    "getCarouselAlias", 
    "hasCustomization", 
    "hasRoles", 
    "itemsCache", 
    "lobbyContext", 
    "restoreCtrl", 
    "restoreTank", 
    "selectTelecomRentalVehicle", 
    "setFilter", 
    "setRowCount", 
    "updateAvailability", 
    "updateParams", 
    "updateVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._TankCarousel__onFittingUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._TankCarousel__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._TankCarousel__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._TankCarousel__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._getFiltersPopoverAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._getFiltersVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._getInitialFilterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contexts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._onCarouselSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._updateDynamicFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.buyRentPromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.buySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.buyTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.getCarouselAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.hasCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.hasRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.restoreTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.selectTelecomRentalVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.setRowCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.updateAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.updateParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.updateVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "as_rowCountS", 
    "as_scrollToSlotS", 
    "as_setSmallDoubleCarouselS", 
    "as_useExtendedCarouselS", 
    "buyRentPromotion", 
    "buySlot", 
    "buyTank", 
    "getCarouselAlias", 
    "restoreTank", 
    "selectTelecomRentalVehicle", 
    "setFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.as_rowCountS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.as_scrollToSlotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.as_setSmallDoubleCarouselS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.as_useExtendedCarouselS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.buyRentPromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.buySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.buyTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.getCarouselAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.restoreTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.selectTelecomRentalVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel._removeFilterByNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filters, filterNames)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.getButtonsAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.getFilterSetupContexts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xpRateMultiplier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.showStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defaultSection=for_sell, tabId=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.showTechTree

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.showTelecomRentalPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.buyRentPromotion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.buySlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.as_setSmallDoubleCarouselS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.selectTelecomRentalVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.getCarouselAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.buyTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.restoreTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.as_scrollToSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.as_useExtendedCarouselS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.as_rowCountS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarouselMeta.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.STORAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **INHERITS** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.buyRentPromotion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.buySlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.restoreTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.buyTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._TankCarousel__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._getFiltersVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.hasRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._updateDynamicFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._TankCarousel__onFittingUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.updateParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.hasCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.updateAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.selectTelecomRentalVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.getCarouselAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._getInitialFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._onCarouselSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._getFiltersPopoverAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._TankCarousel__onInventoryUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.setRowCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel._TankCarousel__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.BonusCapsConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TANK_CAROUSEL_FILTER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TANK_CAROUSEL_FILTER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TANK_CAROUSEL_FILTER.getRolesLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._onTelecomRentalsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._isSuitableForQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._getFrontIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._buildSupplyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider.updateDynamicFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider.getHiddenDynamicFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._getAdditionalItemsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._updateDynamicFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._isTelecomRentalsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._getFrontAdditionalItemsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider.updateSupplies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._getSupplyIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._buildTelecomRentalVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._buildFrontSupplyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._buildVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._buildRentPromitionVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider._onTelecomPendingRentChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.HangarCarouselDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.Configs - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.Configs._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)