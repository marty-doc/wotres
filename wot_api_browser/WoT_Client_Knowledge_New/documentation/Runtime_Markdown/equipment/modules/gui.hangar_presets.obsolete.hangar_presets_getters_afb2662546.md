# gui.hangar_presets.obsolete.hangar_presets_getters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.hangar_presets.obsolete.hangar_presets_getters
- **Objects:** 154
- **Updated:** 2026-12-02 11:05:58

## Objects

### gui.hangar_presets.obsolete.hangar_presets_getters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BasePresetsGetter", 
    "DefaultHangarControlsHelper", 
    "DefaultPresetsGetter", 
    "DefaultQuestFlagsGetter", 
    "EmptyPresetsGetter", 
    "HANGAR_CONSTS", 
    "IMapboxController", 
    "IPresetsGetter", 
    "IRankedBattlesController", 
    "MapboxPresetsGetter", 
    "MapboxQuestFlagsGetter", 
    "RandomHangarControlsHelper", 
    "RandomPresetsGetter", 
    "RankedPresetsGetter", 
    "RankedQuestFlagsGetter", 
    "SpecBattlePresetsGetter", 
    "dependency", 
    "ifComponentInPreset", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_HANGAR_CONTROLS_HELPER", 
    "_QUEST_FLAGS_GETTER", 
    "_getQuestFlagsGetter", 
    "getAmmoInjectViewAlias", 
    "getCarouselSettings", 
    "getHangarControlsHelper", 
    "getHangarHeaderBlock", 
    "getHangarWidgetAlias", 
    "getPreset"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter._getQuestFlagsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getAmmoInjectViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (presetGetter, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getCarouselSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (presetGetter, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter"
}

**Additional Topics:** Hangar and Garage, User Interface, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getHangarControlsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getHangarHeaderBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (presetGetter, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getHangarWidgetAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (presetGetter, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.DefaultHangarControlsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getEasyTankEquipSetupData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.DefaultHangarControlsHelper.getEasyTankEquipSetupData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, needToShowRepairButton, isAvailableForVehicleByLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultHangarControlsHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter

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

### gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter._HANGAR_CONTROLS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter._QUEST_FLAGS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.obsolete.hangar_presets_getters.DefaultQuestFlagsGetter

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

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_DEFAULT_AMMO_INJECT_VIEW_ALIAS", 
    "_DEFAULT_AMMO_SETUP_VIEW_ALIAS", 
    "getAmmoInjectViewAlias", 
    "getAmmoSetupViewAlias", 
    "getCarouselSettings", 
    "getDefaultAmmoInjectViewAlias", 
    "getDefaultAmmoSetupViewAlias", 
    "getDefaultCarouselSettings", 
    "getDefaultHangarAlertBlock", 
    "getDefaultHangarControlsHelper", 
    "getDefaultHangarHeaderBlock", 
    "getDefaultHangarWidgetAlias", 
    "getDefaultPreset", 
    "getHangarAlertBlock", 
    "getHangarControlsHelper", 
    "getHangarHeaderBlock", 
    "getHangarWidgetAlias", 
    "getPreset"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getAmmoInjectViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getAmmoSetupViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getCarouselSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** Hangar and Garage, User Interface, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultAmmoInjectViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultAmmoSetupViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultCarouselSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** Hangar and Garage, User Interface, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarControlsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarHeaderBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarWidgetAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarControlsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarHeaderBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarWidgetAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.HANGAR_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALERT_MESSAGE", 
    "AMMUNITION", 
    "AMMUNITION_INJECT", 
    "CAROUSEL", 
    "CREW", 
    "DAILY_QUEST", 
    "HEADER", 
    "HEADER_QUEST_FLAGS", 
    "HEADER_WIDGET", 
    "PRESTIGE_WIDGET", 
    "SWITCH_MODE", 
    "VEHICLE_PARAMETERS", 
    "VEHICLE_RESEARCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getAmmoInjectViewAlias", 
    "getAmmoSetupViewAlias", 
    "getCarouselSettings", 
    "getHangarAlertBlock", 
    "getHangarControlsHelper", 
    "getHangarHeaderBlock", 
    "getHangarWidgetAlias", 
    "getPreset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getAmmoInjectViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getAmmoSetupViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getCarouselSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter"
}

**Additional Topics:** Hangar and Garage, User Interface, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarControlsHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarHeaderBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarWidgetAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter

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

### gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter._QUEST_FLAGS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter.getHangarAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.MapboxQuestFlagsGetter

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

### gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RES_SHORTCUT", 
    "_RandomHangarControlsHelper__easyTankEquipController", 
    "_RandomHangarControlsHelper__limitedUIController", 
    "getEasyTankEquipSetupData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper._RES_SHORTCUT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper"
}

**Additional Topics:** XML and Game Configuration, User Interface, Hangar and Garage, Controls and Input

### gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper.getEasyTankEquipSetupData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, needToShowRepairButton, isAvailableForVehicleByLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.hangar_presets.obsolete.hangar_presets_getters.RandomPresetsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_HANGAR_CONTROLS_HELPER"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.RandomPresetsGetter._HANGAR_CONTROLS_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.RandomPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_QUEST_FLAGS_GETTER", 
    "_RankedPresetsGetter__rankedController", 
    "getHangarAlertBlock"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter._QUEST_FLAGS_GETTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter.getHangarAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.RankedQuestFlagsGetter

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.obsolete.hangar_presets_getters.SpecBattlePresetsGetter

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

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_getters.SpecBattlePresetsGetter._getQuestFlagsGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.SpecBattlePresetsGetter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### gui.hangar_presets.obsolete.hangar_presets_getters.ifComponentInPreset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (componentType=, defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

## Relationships

- gui.hangar_presets.obsolete.hangar_presets_getters.DefaultHangarControlsHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.DefaultHangarControlsHelper - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.DefaultHangarControlsHelper.getEasyTankEquipSetupData (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper._RES_SHORTCUT (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper.getEasyTankEquipSetupData (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isEnabled (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isActive (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.showSurvey (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.surveyManager (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_getters.DefaultQuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.RankedQuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.SpecBattlePresetsGetter - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.SpecBattlePresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.SpecBattlePresetsGetter._getQuestFlagsGetter (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.MapboxQuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getAmmoSetupViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarControlsHelper (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getCarouselSettings (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarWidgetAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getAmmoInjectViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarHeaderBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.HANGAR_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter._QUEST_FLAGS_GETTER (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter._HANGAR_CONTROLS_HELPER (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.RandomPresetsGetter - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.RandomPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.RandomPresetsGetter._HANGAR_CONTROLS_HELPER (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultCarouselSettings (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarControlsHelper (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarHeaderBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getCarouselSettings (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultAmmoInjectViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getAmmoSetupViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultAmmoSetupViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarControlsHelper (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarWidgetAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarWidgetAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getAmmoInjectViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarHeaderBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter._QUEST_FLAGS_GETTER (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter._QUEST_FLAGS_GETTER (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getHangarControlsHelper (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getCarouselSettings (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter._getQuestFlagsGetter (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getHangarWidgetAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getAmmoInjectViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getHangarHeaderBlock (Runtime class dictionary)