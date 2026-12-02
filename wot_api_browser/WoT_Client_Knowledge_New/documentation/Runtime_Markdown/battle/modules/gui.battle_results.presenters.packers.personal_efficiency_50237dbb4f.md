# gui.battle_results.presenters.packers.personal_efficiency

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.personal_efficiency
- **Objects:** 26
- **Updated:** 2026-12-02 11:04:35

## Objects

### gui.battle_results.presenters.packers.personal_efficiency

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/personal_efficiency.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DetailedPersonalEfficiencyItemModel", 
    "EFFICIENCY_ITEMS_TO_PROPERTIES", 
    "IBattleResultsPacker", 
    "PersonalEfficiency", 
    "PersonalEfficiencyModel", 
    "ValueType", 
    "_RECORD", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CRITICAL_DAMAGE", 
    "DAMAGE_ASSISTED", 
    "DAMAGE_BLOCKED_BY_ARMOR", 
    "DAMAGE_DEALT", 
    "KILLED", 
    "NO_DAMAGE_DIRECT_HITS_RECIEVEVD", 
    "PIERCINGS", 
    "RICKOCHETS_RECEIVED", 
    "SPOTTED", 
    "STUN", 
    "STUN_COUNT", 
    "_initialize", 
    "getParamType", 
    "getValue", 
    "setParamType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.getParamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.setParamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker.updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_DEFAULT_PARAMS", 
    "_EFFICIENCY_ITEM_MODEL_CLS", 
    "_PARAMETERS", 
    "_VALUE_EXTRACTORS", 
    "_VALUE_TYPES", 
    "_createParameterModel", 
    "_getParameterList", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency._EFFICIENCY_ITEM_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency._createParameterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, parameter, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency._getParameterList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getParamType", 
    "getValue", 
    "getValueType", 
    "setParamType", 
    "setValue", 
    "setValueType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.getParamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.getValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.setParamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.setValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.ValueType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "INTEGER", 
    "NON_NEGATIVE_INTEGER", 
    "TIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.personal_efficiency.ValueType._member_type_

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
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.ValueType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.personal_efficiency._RECORD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.setValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.getValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.getParamType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.setParamType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency._createParameterModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency._getParameterList (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency._EFFICIENCY_ITEM_MODEL_CLS (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.ValueType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_efficiency.ValueType - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.ValueType._member_type_ (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.setValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.getValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.getParamType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.setParamType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.getValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.setValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.presenters.packers.personal_efficiency._RECORD - **INHERITS** -> __builtin__.object (Runtime class __bases__)