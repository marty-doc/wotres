# gui.hangar_presets.providers.spec_battle_dynamic_gui_providers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.hangar_presets.providers.spec_battle_dynamic_gui_providers
- **Objects:** 72
- **Updated:** 2026-12-02 11:06:00

## Objects

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_presets/providers/spec_battle_dynamic_gui_providers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "BaseHangarDynamicGuiProvider", 
    "DEFAULT_SPEC_GUI_SETTINGS", 
    "DefaultHangarVehicleMenuHelper", 
    "DefaultLobbyHeaderHelper", 
    "DefaultMissionsGuiHelper", 
    "EmptyHangarDynamicGuiProvider", 
    "QUEUE_TYPE", 
    "SpecBattleGuiSettings", 
    "SpecBattleHangarDynamicGuiProvider", 
    "SpecBattlePresetsGetter", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.ARENA_BONUS_TYPE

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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.ARENA_GUI_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_VEHICLE_AUTO_SEARCH_HELPER", 
    "_VEHICLE_MENU_HELPER", 
    "_VEHICLE_PLAYLISTS_HELPER", 
    "createAllBonusTypes", 
    "getBonusCapsOverrides", 
    "getLobbyHeaderHelper", 
    "getMissionsHelper", 
    "getSuggestedBonusType", 
    "getVehicleAutoSearchHelper", 
    "getVehicleMenuHelper", 
    "getVehiclePlaylistsHelper"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.createAllBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getBonusCapsOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getLobbyHeaderHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getMissionsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getSuggestedBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getVehicleAutoSearchHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getVehicleMenuHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getVehiclePlaylistsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DEFAULT_SPEC_GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "bonusType", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "modifiersGetter", 
      "type": "__builtin__.instancemethod"
    }, 
    {
      "name": "lobbyHelper", 
      "type": "__builtin__.type"
    }, 
    {
      "name": "missionsHelper", 
      "type": "__builtin__.type"
    }, 
    {
      "name": "vehicleMenuHelper", 
      "type": "__builtin__.type"
    }
  ], 
  "class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultHangarVehicleMenuHelper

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

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultHangarVehicleMenuHelper.getMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultHangarVehicleMenuHelper"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_IN_SQUAD_TOOLTIP_KEY", 
    "_OUT_SQUAD_TOOLTIP_KEY", 
    "_getCommonFightTooltipData", 
    "_getDisabledFightTooltipData", 
    "_getInSquadTooltipData", 
    "_getLobbyHeaderSuitableTypes", 
    "_getOutSquadTooltipData", 
    "getFightControlTooltipData", 
    "getFooterType", 
    "getHeaderType", 
    "getSquadControlTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getCommonFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getInSquadTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getOutSquadTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getFightControlTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad, isFightBtnDisabled, isNavigationEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getFooterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getHeaderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getSquadControlTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper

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
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_DEFAULT_BATTLE_MODIFIERS", 
    "_DEFAULT_PRESETS_GETTER", 
    "createAllBonusTypes", 
    "createByPrbEntity", 
    "getBattleModifiers", 
    "getBonusCapsOverrides", 
    "getDefaultBattleModifiers", 
    "getDefaultBonusCapsOverrides", 
    "getDefaultLobbyHeaderHelper", 
    "getDefaultMissionsHelper", 
    "getDefaultPresetsGetter", 
    "getDefaultSuggestedBonusType", 
    "getDefaultVehicleAutoSearchHelper", 
    "getDefaultVehicleMenuHelper", 
    "getDefaultVehiclePlaylistsHelper", 
    "getLobbyHeaderHelper", 
    "getMissionsHelper", 
    "getPresetsGetter", 
    "getSuggestedBonusType", 
    "getVehicleAutoSearchHelper", 
    "getVehicleMenuHelper", 
    "getVehiclePlaylistsHelper"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider._DEFAULT_BATTLE_MODIFIERS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.createAllBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.createByPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getBattleModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getBonusCapsOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultBattleModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultBonusCapsOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultLobbyHeaderHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultMissionsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultPresetsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultSuggestedBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultVehicleAutoSearchHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultVehicleMenuHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultVehiclePlaylistsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getLobbyHeaderHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getMissionsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getPresetsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getSuggestedBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getVehicleAutoSearchHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getVehicleMenuHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getVehiclePlaylistsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.QUEUE_TYPE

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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SpecBattleGuiSettings(bonusType, modifiersGetter, lobbyHelper, missionsHelper, vehicleMenuHelper)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusType", 
    "lobbyHelper", 
    "missionsHelper", 
    "modifiersGetter", 
    "vehicleMenuHelper"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SpecBattleGuiSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SpecBattleGuiSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.bonusType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.lobbyHelper

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.missionsHelper

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.modifiersGetter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.vehicleMenuHelper

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GUI_TYPE_TO_SPEC_SETTINGS", 
    "createAllBonusTypes", 
    "createByPrbEntity", 
    "getBattleModifiers", 
    "getLobbyHeaderHelper", 
    "getMissionsHelper", 
    "getPresetsGetter", 
    "getSuggestedBonusType", 
    "getVehicleMenuHelper"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.createAllBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.createByPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getBattleModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getLobbyHeaderHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getMissionsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getPresetsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getSuggestedBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getVehicleMenuHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattlePresetsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GUI_TYPE_TO_QUEST_FLAGS", 
    "_getQuestFlagsGetter"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattlePresetsGetter._getQuestFlagsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattlePresetsGetter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getFightControlTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getSquadControlTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getInSquadTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getCommonFightTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider._DEFAULT_BATTLE_MODIFIERS (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.createByPrbEntity (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattlePresetsGetter - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattlePresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattlePresetsGetter._getQuestFlagsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultHangarVehicleMenuHelper - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper.IHangarVehicleMenuHelper (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultHangarVehicleMenuHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultHangarVehicleMenuHelper.getMenuEntries (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.createByPrbEntity (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings._make (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings - **DECLARES_PROPERTY** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.vehicleMenuHelper (Runtime property descriptor)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings._replace (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings - **DECLARES_PROPERTY** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.lobbyHelper (Runtime property descriptor)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings - **DECLARES_METHOD** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings._asdict (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings - **DECLARES_PROPERTY** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.bonusType (Runtime property descriptor)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings - **DECLARES_PROPERTY** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.missionsHelper (Runtime property descriptor)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings - **DECLARES_PROPERTY** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.modifiersGetter (Runtime property descriptor)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers - **EXPOSES_RUNTIME_INSTANCE** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings (Instance found in module global namespace)