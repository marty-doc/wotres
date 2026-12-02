# battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider
- **Objects:** 66
- **Updated:** 2026-12-02 10:57:37

## Objects

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/hangar_preset/battle_royale_dynamic_gui_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleRoyaleHangarDynamicGuiProvider", 
    "BattleRoyaleLobbyHeaderHelper", 
    "DefaultHangarDynamicGuiProvider", 
    "IPlatoonController", 
    "QUEUE_TYPE", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.ARENA_BONUS_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_QUEUE_TYPE", 
    "_platoonCtrl", 
    "getSuggestedBonusType"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider.getSuggestedBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_IN_SQUAD_TOOLTIP_KEY", 
    "_OUT_SQUAD_TOOLTIP_KEY", 
    "_getDisabledFightTooltipData", 
    "getFooterType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper._getDisabledFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper.getFooterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._PRESETS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_AUTO_SEARCH_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_MENU_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.QUEUE_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Matchmaker and Matchmaking

## Relationships

- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInCoolDown (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPrbEntity (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInSearch (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getSquadManStates (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.canStartSearch (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.cancelSearch (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.createPlatoon (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.destroyUI (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.leavePlatoon (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInQueue (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.startSearch (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getChannelController (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPopoverParams (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.setPopoverParams (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInPlatoon (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPermissions (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getFunctionalState (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getQueueType (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_MENU_HELPER (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_AUTO_SEARCH_HELPER (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._PRESETS_GETTER (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)