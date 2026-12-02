# gui.hangar_presets.providers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.hangar_presets.providers
- **Objects:** 43
- **Updated:** 2026-12-02 11:05:58

## Objects

### gui.hangar_presets.providers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_presets/providers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "DefaultHangarDynamicGuiProvider", 
    "EventHangarDynamicGuiProvider", 
    "MapboxHangarDynamicGuiProvider", 
    "MapsTrainingHangarDynamicGuiProvider", 
    "QUEUE_TYPE", 
    "RandomHangarDynamicGuiProvider", 
    "RandomNP2HangarDynamicGuiProvider", 
    "RankedHangarDynamicGuiProvider", 
    "SpecBattleHangarDynamicGuiProvider", 
    "WinbackHangarDynamicGuiProvider", 
    "base_dynamic_gui_provider", 
    "default_dynamic_gui_provider", 
    "event_dynamic_gui_provider", 
    "mapbox_dynamic_gui_provider", 
    "maps_training_dynamic_gui_provider", 
    "random_dynamic_gui_providers", 
    "ranked_dynamic_gui_provider", 
    "registerHangarDynamicGuiProvider", 
    "spec_battle_dynamic_gui_providers"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider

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

### gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider._PRESETS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider._VEHICLE_AUTO_SEARCH_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider._VEHICLE_MENU_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.EventHangarDynamicGuiProvider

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

### gui.hangar_presets.providers.EventHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.EventHangarDynamicGuiProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.EventHangarDynamicGuiProvider.getLobbyHeaderHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.EventHangarDynamicGuiProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider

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

### gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider._PRESETS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.MapsTrainingHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_QUEUE_TYPE"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.hangar_presets.providers.MapsTrainingHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.MapsTrainingHangarDynamicGuiProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.hangar_presets.providers.QUEUE_TYPE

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

### gui.hangar_presets.providers.RandomHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_PLAYLISTS_HELPER"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.RandomHangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.RandomHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.RandomHangarDynamicGuiProvider._PRESETS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.RandomHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.RandomHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.RandomHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_PLAYLISTS_HELPER"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider._PRESETS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.RankedHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.hangar_presets.providers.RankedHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.RankedHangarDynamicGuiProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.hangar_presets.providers.RankedHangarDynamicGuiProvider._PRESETS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.RankedHangarDynamicGuiProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider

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

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.createAllBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.createByPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getBattleModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getLobbyHeaderHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getMissionsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getPresetsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getSuggestedBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getVehicleMenuHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.WinbackHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_MISSIONS_HELPER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_PLAYLISTS_HELPER"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.providers.WinbackHangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.WinbackHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.providers.WinbackHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.providers.WinbackHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.providers.registerHangarDynamicGuiProvider

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, processor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- gui.hangar_presets.providers.MapsTrainingHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.MapsTrainingHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.MapsTrainingHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers - **IMPORTS** -> gui.hangar_presets.providers.random_dynamic_gui_providers (Runtime module namespace reference)
- gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider._PRESETS_GETTER (Runtime class dictionary)
- gui.hangar_presets.providers - **IMPORTS** -> gui.hangar_presets.providers.default_dynamic_gui_provider (Runtime module namespace reference)
- gui.hangar_presets.providers - **IMPORTS** -> gui.hangar_presets.providers.spec_battle_dynamic_gui_providers (Runtime module namespace reference)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.createByPrbEntity (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers - **IMPORTS** -> gui.hangar_presets.providers.mapbox_dynamic_gui_provider (Runtime module namespace reference)
- gui.hangar_presets.providers - **IMPORTS** -> gui.hangar_presets.providers.base_dynamic_gui_provider (Runtime module namespace reference)
- gui.hangar_presets.providers.RankedHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.RankedHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.RankedHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.RankedHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.RankedHangarDynamicGuiProvider._PRESETS_GETTER (Runtime class dictionary)
- gui.hangar_presets.providers - **IMPORTS** -> gui.hangar_presets.providers.event_dynamic_gui_provider (Runtime module namespace reference)
- gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider._PRESETS_GETTER (Runtime class dictionary)
- gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider._VEHICLE_MENU_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider._VEHICLE_AUTO_SEARCH_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider._PRESETS_GETTER (Runtime class dictionary)
- gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers - **IMPORTS** -> gui.hangar_presets.providers.ranked_dynamic_gui_provider (Runtime module namespace reference)
- gui.hangar_presets.providers.WinbackHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.WinbackHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.WinbackHangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.WinbackHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.WinbackHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.RandomHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.RandomHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.RandomHangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.RandomHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.RandomHangarDynamicGuiProvider._VEHICLE_PLAYLISTS_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.RandomHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.RandomHangarDynamicGuiProvider._PRESETS_GETTER (Runtime class dictionary)
- gui.hangar_presets.providers.EventHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.EventHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.EventHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- gui.hangar_presets.providers.EventHangarDynamicGuiProvider - **DECLARES_METHOD** -> gui.hangar_presets.providers.EventHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers - **IMPORTS** -> gui.hangar_presets.providers.maps_training_dynamic_gui_provider (Runtime module namespace reference)