# battle_modifiers.gui.impl.lobby.feature.helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_modifiers.gui.impl.lobby.feature.helpers
- **Objects:** 31
- **Updated:** 2026-12-02 10:57:29

## Objects

### battle_modifiers.gui.impl.lobby.feature.helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/feature/helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "GAMEPLAY_IMPACT_MAP", 
    "LimitModel", 
    "LimitType", 
    "MOD_TYPE_MAP", 
    "ModifierModel", 
    "Optional", 
    "PHYS_TYPE_MAP", 
    "TYPE_CHECKING", 
    "USE_TYPE_MAP", 
    "_invalidateLimits", 
    "_packLimitModel", 
    "absolute_import", 
    "packModifierModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getLimitType", 
    "getValue", 
    "setLimitType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.getLimitType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.setLimitType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MAX", 
    "MIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.LimitType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getGameplayImpact", 
    "getLimits", 
    "getLimitsType", 
    "getModificationType", 
    "getPhysicalType", 
    "getResName", 
    "getUseType", 
    "getValue", 
    "setGameplayImpact", 
    "setLimits", 
    "setModificationType", 
    "setPhysicalType", 
    "setResName", 
    "setUseType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getGameplayImpact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getLimitsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getModificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getPhysicalType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getResName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getUseType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setGameplayImpact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setModificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setPhysicalType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setResName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setUseType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers._invalidateLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modifier, limitsModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### battle_modifiers.gui.impl.lobby.feature.helpers._packLimitModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, limitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.lobby.feature.helpers.packModifierModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modifier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- battle_modifiers.gui.impl.lobby.feature.helpers.LimitType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitType - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.LimitType._member_type_ (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setPhysicalType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setValue (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getModificationType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setLimits (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setGameplayImpact (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getPhysicalType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setModificationType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getUseType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setUseType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getLimits (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getLimitsType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel._initialize (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getGameplayImpact (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getResName (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getValue (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setResName (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.getLimitType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.setValue (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel._initialize (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.getValue (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.setLimitType (Runtime class dictionary)