# fun_random.gui.feature.sub_modes.dev_sub_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.sub_modes.dev_sub_mode
- **Objects:** 48
- **Updated:** 2026-12-02 10:59:25

## Objects

### fun_random.gui.feature.sub_modes.dev_sub_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/sub_modes/dev_sub_mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FunBaseSubMode", 
    "FunDevSubMode", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode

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

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._FunBaseSubMode__createConfigurationProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._FunBaseSubMode__getAllowedVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._FunBaseSubMode__getSuitableVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._PERIOD_INFO_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._addSubModeDefaultAccountSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._createSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleInfo, seasonData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._subModeStatusTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._subModeStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getCarouselBaseCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getEventEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getPerformanceAlertGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSubModeImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isLastActiveCycleEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isSquadAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isSuitableVehicleAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.resolveVehicleViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewState, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode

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

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode._subModeStatusTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode._subModeStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode._updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.sub_modes.dev_sub_mode._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- fun_random.gui.feature.sub_modes.dev_sub_mode - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **INHERITS** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **INHERITS** -> gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getPriority (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._PERIOD_INFO_CLASS (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getCarouselBaseCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSubModeImpl (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._createSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isLastActiveCycleEnded (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._FunBaseSubMode__getAllowedVehiclesCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._subModeStatusUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getPerformanceAlertGroup (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._FunBaseSubMode__createConfigurationProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.resolveVehicleViewState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isBattlesPossible (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.init (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.hasSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._subModeStatusTick (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._FunBaseSubMode__getSuitableVehiclesCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getIconsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getModeSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isEntryPointAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isSuitableVehicleAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isSuitableVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isSquadAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode._addSubModeDefaultAccountSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getEventEndTimestamp (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.isAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunBaseSubMode.getSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode - **IMPORTS** -> logging (Runtime module namespace reference)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode - **INHERITS** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.startNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode._subModeStatusTick (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode._subModeStatusUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.clearNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.stopNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode._updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.dev_sub_mode.FunDevSubMode.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.dev_sub_mode - **IMPORTS** -> typing (Runtime module namespace reference)