# gui.hangar_presets.providers.event_dynamic_gui_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.hangar_presets.providers.event_dynamic_gui_provider
- **Objects:** 17
- **Updated:** 2026-12-02 11:05:59

## Objects

### gui.hangar_presets.providers.event_dynamic_gui_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_presets/providers/event_dynamic_gui_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "DefaultHangarDynamicGuiProvider", 
    "EventHangarDynamicGuiProvider", 
    "EventLobbyHeaderHelper", 
    "QUEUE_TYPE"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.event_dynamic_gui_provider.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider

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

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._PRESETS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_AUTO_SEARCH_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_MENU_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.event_dynamic_gui_provider.EventHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_QUEUE_TYPE", 
    "getLobbyHeaderHelper"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.event_dynamic_gui_provider.EventHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.event_dynamic_gui_provider.EventHangarDynamicGuiProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.event_dynamic_gui_provider.EventHangarDynamicGuiProvider.getLobbyHeaderHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.event_dynamic_gui_provider.EventHangarDynamicGuiProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.event_dynamic_gui_provider.EventLobbyHeaderHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EventLobbyHeaderHelper__bonusCapsOverrides", 
    "_EventLobbyHeaderHelper__bonusType", 
    "_OUT_SQUAD_TOOLTIP_KEY", 
    "_getDisabledFightTooltipData", 
    "isEventSquadEnable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.event_dynamic_gui_provider.EventLobbyHeaderHelper._getDisabledFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.event_dynamic_gui_provider.EventLobbyHeaderHelper"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.event_dynamic_gui_provider.EventLobbyHeaderHelper.isEventSquadEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.event_dynamic_gui_provider.EventLobbyHeaderHelper"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.event_dynamic_gui_provider.QUEUE_TYPE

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

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Matchmaker and Matchmaking

## Relationships

- gui.hangar_presets.providers.event_dynamic_gui_provider.EventLobbyHeaderHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- gui.hangar_presets.providers.event_dynamic_gui_provider.EventLobbyHeaderHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.event_dynamic_gui_provider.EventLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.event_dynamic_gui_provider.EventLobbyHeaderHelper - **DECLARES_METHOD** -> gui.hangar_presets.providers.event_dynamic_gui_provider.EventLobbyHeaderHelper.isEventSquadEnable (Runtime class dictionary)
- gui.hangar_presets.providers.event_dynamic_gui_provider.EventHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.event_dynamic_gui_provider.EventHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.event_dynamic_gui_provider.EventHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.event_dynamic_gui_provider.EventHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.event_dynamic_gui_provider.EventHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_MENU_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._VEHICLE_AUTO_SEARCH_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider._PRESETS_GETTER (Runtime class dictionary)
- gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.event_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)