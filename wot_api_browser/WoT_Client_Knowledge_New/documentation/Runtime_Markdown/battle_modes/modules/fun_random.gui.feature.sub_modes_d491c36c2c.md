# fun_random.gui.feature.sub_modes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.sub_modes
- **Objects:** 52
- **Updated:** 2026-12-02 10:59:25

## Objects

### fun_random.gui.feature.sub_modes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/sub_modes/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "FunBaseSubMode", 
    "FunDevSubMode", 
    "FunSubModeImpl", 
    "absolute_import", 
    "base_sub_mode", 
    "collectFunRandomSubMode", 
    "createFunSubMode", 
    "dev_sub_mode", 
    "registerFunRandomSubMode", 
    "registerFunRandomSubModes", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_CONFIGURATION_PATH", 
    "_FunBaseSubMode__createConfigurationProvider", 
    "_FunBaseSubMode__getAllowedVehiclesCriteria", 
    "_FunBaseSubMode__getSuitableVehiclesCriteria", 
    "_FunBaseSubMode__itemsCache", 
    "_PERIOD_INFO_CLASS", 
    "_addSubModeDefaultAccountSettings", 
    "_createSeason", 
    "_em", 
    "_modifiersDataProvider", 
    "_performanceAlertInfo", 
    "_settings", 
    "_subModeStatusTick", 
    "_subModeStatusUpdate", 
    "_updateSettings", 
    "destroy", 
    "getAssetsPointer", 
    "getCarouselBaseCriteria", 
    "getConfigurationModel", 
    "getEventEndTimestamp", 
    "getIconsResRoot", 
    "getLocalsResRoot", 
    "getModeSettings", 
    "getModifiersDataProvider", 
    "getPerformanceAlertGroup", 
    "getPriority", 
    "getSettings", 
    "getSubModeID", 
    "getSubModeImpl", 
    "getSuitableVehicles", 
    "getTimer", 
    "hasSuitableVehicles", 
    "init", 
    "isAvailable", 
    "isBattlesPossible", 
    "isEnabled", 
    "isEntryPointAvailable", 
    "isLastActiveCycleEnded", 
    "isSquadAvailable", 
    "isSuitableVehicle", 
    "isSuitableVehicleAvailable", 
    "resolveVehicleViewState", 
    "updateSettings"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode", 
    "gui.game_control.season_provider.SeasonProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode._FunBaseSubMode__createConfigurationProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.sub_modes.FunBaseSubMode._FunBaseSubMode__getAllowedVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.FunBaseSubMode._FunBaseSubMode__getSuitableVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.FunBaseSubMode._PERIOD_INFO_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode._addSubModeDefaultAccountSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.FunBaseSubMode._createSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleInfo, seasonData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode._subModeStatusTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### fun_random.gui.feature.sub_modes.FunBaseSubMode._subModeStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode._updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.FunBaseSubMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getCarouselBaseCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getEventEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getPerformanceAlertGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getSubModeImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.FunBaseSubMode.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### fun_random.gui.feature.sub_modes.FunBaseSubMode.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.FunBaseSubMode.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isLastActiveCycleEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isSquadAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.FunBaseSubMode.isSuitableVehicleAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.FunBaseSubMode.resolveVehicleViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewState, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### fun_random.gui.feature.sub_modes.FunBaseSubMode.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.FunDevSubMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_subModeStatusTick", 
    "_subModeStatusUpdate", 
    "_updateSettings", 
    "clearNotification", 
    "destroy", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunDevSubMode._subModeStatusTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### fun_random.gui.feature.sub_modes.FunDevSubMode._subModeStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunDevSubMode._updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.FunDevSubMode.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.sub_modes.FunDevSubMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.FunDevSubMode.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.sub_modes.FunDevSubMode.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.FunDevSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.sub_modes.FunSubModeImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DEV_TEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.collectFunRandomSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subModeImpl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.createFunSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subModeSettings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.registerFunRandomSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subModeImpl, subMode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.registerFunRandomSubModes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.feature.sub_modes - **IMPORTS** -> fun_random.gui.feature.sub_modes.dev_sub_mode (Runtime module namespace reference)
- fun_random.gui.feature.sub_modes.FunDevSubMode - **INHERITS** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunDevSubMode.startNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunDevSubMode._subModeStatusTick (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunDevSubMode._subModeStatusUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunDevSubMode.clearNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunDevSubMode.stopNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunDevSubMode._updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunDevSubMode.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunSubModeImpl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **INHERITS** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **INHERITS** -> gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getPriority (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode._PERIOD_INFO_CLASS (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getCarouselBaseCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getSubModeImpl (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode._updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode._createSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.isLastActiveCycleEnded (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode._FunBaseSubMode__getAllowedVehiclesCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode._subModeStatusUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getPerformanceAlertGroup (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode._FunBaseSubMode__createConfigurationProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.resolveVehicleViewState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.isBattlesPossible (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.init (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.hasSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode._subModeStatusTick (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode._FunBaseSubMode__getSuitableVehiclesCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getIconsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getModeSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.isEntryPointAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.isSuitableVehicleAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.isSuitableVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.isSquadAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode._addSubModeDefaultAccountSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getEventEndTimestamp (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.isAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.FunBaseSubMode.getSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes - **IMPORTS** -> fun_random.gui.feature.sub_modes.base_sub_mode (Runtime module namespace reference)