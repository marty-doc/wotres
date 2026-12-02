# gui.override_scaleform_views_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.override_scaleform_views_manager
- **Objects:** 11
- **Updated:** 2026-12-02 11:14:46

## Objects

### gui.override_scaleform_views_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/override_scaleform_views_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "SoftException", 
    "_OverrideScaleFormViewsManager", 
    "absolute_import", 
    "g_overrideScaleFormViewsConfig", 
    "importlib"
  ]
}

### gui.override_scaleform_views_manager.ARENA_GUI_TYPE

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

### gui.override_scaleform_views_manager.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_OverrideScaleFormViewsManager__initHandlers", 
    "_activeContextMenuAliases", 
    "_activeViewAliases", 
    "_battlePackages", 
    "_lobbyPackages", 
    "activeExtensionsCMAliases", 
    "activeExtensionsViewAliases", 
    "battlePackages", 
    "initExtensionBattlePackages", 
    "initExtensionLobbyPackages", 
    "lobbyPackages"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager._OverrideScaleFormViewsManager__initHandlers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager"
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.activeExtensionsCMAliases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager"
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.activeExtensionsViewAliases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager"
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.battlePackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager"
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.initExtensionBattlePackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extensionName, battlePackages, arenaGUIType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager"
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.initExtensionLobbyPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extensionName, lobbyPackages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager"
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.lobbyPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager"
}

## Relationships

- gui.override_scaleform_views_manager.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager - **DECLARES_PROPERTY** -> gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.activeExtensionsViewAliases (Runtime property descriptor)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager - **DECLARES_METHOD** -> gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.initExtensionLobbyPackages (Runtime class dictionary)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager - **DECLARES_PROPERTY** -> gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.activeExtensionsCMAliases (Runtime property descriptor)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager - **DECLARES_PROPERTY** -> gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.lobbyPackages (Runtime property descriptor)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager - **DECLARES_METHOD** -> gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.initExtensionBattlePackages (Runtime class dictionary)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager - **DECLARES_METHOD** -> gui.override_scaleform_views_manager._OverrideScaleFormViewsManager._OverrideScaleFormViewsManager__initHandlers (Runtime class dictionary)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager - **DECLARES_PROPERTY** -> gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.battlePackages (Runtime property descriptor)
- gui.override_scaleform_views_manager - **IMPORTS** -> importlib (Runtime module namespace reference)