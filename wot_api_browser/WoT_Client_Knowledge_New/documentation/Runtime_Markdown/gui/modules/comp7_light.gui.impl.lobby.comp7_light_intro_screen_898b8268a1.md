# comp7_light.gui.impl.lobby.comp7_light_intro_screen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.comp7_light_intro_screen
- **Objects:** 63
- **Updated:** 2026-12-02 10:58:43

## Objects

### comp7_light.gui.impl.lobby.comp7_light_intro_screen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/comp7_light_intro_screen.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "COMP7_LIGHT_TOOLTIPS", 
    "Comp7LightIntroScreen", 
    "IComp7LightController", 
    "IntroScreen", 
    "IntroScreenModel", 
    "SeasonName", 
    "SeasonState", 
    "YearState", 
    "absolute_import", 
    "dependency", 
    "updateComp7LightLastSeason"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.COMP7_LIGHT_TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "COMP7_LIGHT_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_LIGHT_CALENDAR_DAY_INFO", 
    "COMP7_LIGHT_LOBBY_SET", 
    "COMP7_LIGHT_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_LIGHT_SELECTOR_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7LightIntroScreen__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_modeController", 
    "_modelClazz", 
    "_onLoaded", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._calendarDayTooltipID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._modelClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._seasonNameClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._yearStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_IntroScreen__addListeners", 
    "_IntroScreen__onClose", 
    "_IntroScreen__onPollServerTime", 
    "_IntroScreen__onStatusUpdated", 
    "_IntroScreen__removeListeners", 
    "_IntroScreen__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_finalize", 
    "_modeController", 
    "_modelClazz", 
    "_onLoading", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_updateData", 
    "_yearStateClazz", 
    "createToolTip", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__onPollServerTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__onStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._calendarDayTooltipID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._modelClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._seasonNameClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._yearStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getScheduleInfoType", 
    "getVehicleLevels", 
    "getVehicleLevelsType", 
    "onClose", 
    "scheduleInfo", 
    "setVehicleLevels"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.getScheduleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.getVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.getVehicleLevelsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.scheduleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.setVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonName"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "END", 
    "ENDSOON", 
    "JUSTSTARTED", 
    "NOTSTARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.YearState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "FINISHED", 
    "NOTSTARTED", 
    "OFFSEASON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.YearState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.YearState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.updateComp7LightLastSeason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__onStatusUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__onPollServerTime (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._modelClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__onClose (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._updateData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._yearStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen - **INHERITS** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._yearStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._modelClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._onLoaded (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.COMP7_LIGHT_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonName - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonName._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonState._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.YearState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.YearState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.YearState._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.scheduleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.getVehicleLevelsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.getScheduleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.getVehicleLevels (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.setVehicleLevels (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getRoleEquipment (Runtime class dictionary)