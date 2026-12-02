# fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider
- **Objects:** 41
- **Updated:** 2026-12-02 10:59:28

## Objects

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/hangar_presets/fun_hangar_dynamic_gui_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BaseHangarDynamicGuiProvider", 
    "DefaultMissionsGuiHelper", 
    "FunRandomHangarDynamicGuiProvider", 
    "FunRandomHangarVehicleMenuHelper", 
    "FunRandomLobbyHeaderHelper", 
    "FunSubModesWatcher", 
    "absolute_import", 
    "hasDesiredSubMode"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider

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

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.createAllBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getBonusCapsOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getLobbyHeaderHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getMissionsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getSuggestedBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleAutoSearchHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleMenuHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehiclePlaylistsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper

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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_VEHICLE_MENU_HELPER", 
    "getBattleModifiers"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider._MISSIONS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider._VEHICLE_MENU_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider.getBattleModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarVehicleMenuHelper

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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarVehicleMenuHelper.getMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarVehicleMenuHelper"
}

**Additional Topics:** Hangar and Garage, User Interface, Vehicles

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper._getDisabledFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper._getOutSquadTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

## Relationships

- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.ARENA_BONUS_TYPE - **INHERITS** -> constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.ARENA_BONUS_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehiclePlaylistsHelper (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getBonusCapsOverrides (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleAutoSearchHelper (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarVehicleMenuHelper - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper.IHangarVehicleMenuHelper (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarVehicleMenuHelper - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarVehicleMenuHelper.getMenuEntries (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider - **INHERITS** -> gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider._VEHICLE_MENU_HELPER (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider._MISSIONS_HELPER (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider._LOBBY_HEADER_HELPER (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper - **DECLARES_METHOD** -> fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)