# gui.battle_results.presenters.packers.team.statistics_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.team.statistics_packer
- **Objects:** 30
- **Updated:** 2026-12-02 11:04:36

## Objects

### gui.battle_results.presenters.packers.team.statistics_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DetailedStatsParameterModel", 
    "IStatisticsPacker", 
    "REGULAR_PARAMETERS", 
    "RegularParamType", 
    "SimpleStatsParameterModel", 
    "SoftException", 
    "Statistics", 
    "deepcopy", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getDetails", 
    "getDetailsType", 
    "setDetails"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.simple_stats_parameter_model.SimpleStatsParameterModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel.getDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel.getDetailsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel.setDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.IStatisticsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.IStatisticsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, info, battleResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.IStatisticsPacker"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.RegularParamType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ARTILLERYSTRIKE", 
    "CAPTUREPOINTSVAL", 
    "DAMAGEASSISTED", 
    "DAMAGEASSISTEDSELF", 
    "DAMAGEASSISTEDSTUN", 
    "DAMAGEASSISTEDSTUNSELF", 
    "DAMAGEBLOCKEDBYARMOR", 
    "DAMAGEDEALT", 
    "DAMAGEDKILLED", 
    "DIRECTHITSRECEIVED", 
    "EXPLOSIONHITS", 
    "EXPLOSIONHITSRECEIVED", 
    "HITS", 
    "MILEAGE", 
    "NODAMAGEDIRECTHITSRECEIVED", 
    "PIERCINGSRECEIVED", 
    "SHOTS", 
    "SNIPERDAMAGEDEALT", 
    "SPOTTED", 
    "STUNDURATION", 
    "STUNNUM", 
    "TEAMHITSDAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.RegularParamType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.RegularParamType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getLabel", 
    "getLabelKey", 
    "getParamValueType", 
    "getValue", 
    "getValueType", 
    "setLabel", 
    "setLabelKey", 
    "setParamValueType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getLabelKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getParamValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setLabelKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setParamValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.SoftException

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_STATS_PARAMETERS", 
    "_Statistics__ALL_PARAMETERS", 
    "_Statistics__packDetails", 
    "_Statistics__packParameter", 
    "_Statistics__packValue", 
    "_getAllParameters", 
    "_packParamLabel", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IStatisticsPacker"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics._Statistics__packDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, detailsModel, paramType, info, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.Statistics"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics._Statistics__packParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, paramSettings, info, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.Statistics"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics._Statistics__packValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.Statistics"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics._getAllParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.Statistics"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics._packParamLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, paramSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.Statistics"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, info, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.Statistics"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.statistics_packer.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.presenters.packers.team.statistics_packer.Statistics - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IStatisticsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.Statistics.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.Statistics._Statistics__packValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.Statistics._getAllParameters (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.Statistics._Statistics__packDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.Statistics._packParamLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.Statistics._Statistics__packParameter (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.RegularParamType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.statistics_packer.RegularParamType - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.RegularParamType._member_type_ (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setParamValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getLabelKey (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getParamValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setLabelKey (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.simple_stats_parameter_model.SimpleStatsParameterModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel.getDetailsType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel.getDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel.setDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.statistics_packer.IStatisticsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.statistics_packer.IStatisticsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.statistics_packer.IStatisticsPacker.packModel (Runtime class dictionary)