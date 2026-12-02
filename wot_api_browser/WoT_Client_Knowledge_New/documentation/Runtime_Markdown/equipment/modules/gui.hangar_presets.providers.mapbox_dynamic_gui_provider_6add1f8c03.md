# gui.hangar_presets.providers.mapbox_dynamic_gui_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.hangar_presets.providers.mapbox_dynamic_gui_provider
- **Objects:** 23
- **Updated:** 2026-12-02 11:05:59

## Objects

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_presets/providers/mapbox_dynamic_gui_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "DefaultHangarDynamicGuiProvider", 
    "MapboxHangarDynamicGuiProvider", 
    "MapboxLobbyHeaderHelper", 
    "MapboxMissionsGuiHelper", 
    "MapboxPresetsGetter", 
    "QUEUE_TYPE"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.ARENA_BONUS_TYPE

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

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider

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

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._PRESETS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_AUTO_SEARCH_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_MENU_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider._PRESETS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxLobbyHeaderHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_IN_SQUAD_TOOLTIP_KEY", 
    "_OUT_SQUAD_TOOLTIP_KEY", 
    "_getDisabledFightTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxLobbyHeaderHelper._getDisabledFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxLobbyHeaderHelper"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper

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

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_MapboxPresetsGetter__mapboxController", 
    "_QUEST_FLAGS_GETTER", 
    "getHangarAlertBlock"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter._QUEST_FLAGS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter.getHangarAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.QUEUE_TYPE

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

## Relationships

- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter._QUEST_FLAGS_GETTER (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxLobbyHeaderHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxLobbyHeaderHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_MENU_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_AUTO_SEARCH_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._PRESETS_GETTER (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider._PRESETS_GETTER (Runtime class dictionary)