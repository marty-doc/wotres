# items.params_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.params_utils
- **Objects:** 31
- **Updated:** 2026-12-02 11:20:14

## Objects

### items.params_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/params_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AttributeModifier", 
    "IS_CGF_DUMP", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "IS_LOAD_GLOSSARY", 
    "IS_WEB", 
    "OverheatGunParams", 
    "TemperatureGunParams", 
    "absolute_import", 
    "convertModifiersList", 
    "division", 
    "extractModifier", 
    "getHeatedAimingTime", 
    "getHeatedShotDispersion", 
    "getTemperatureModifier", 
    "getTemperatureRateOfFire", 
    "namedtuple", 
    "round_py2_style", 
    "typing"
  ]
}

### items.params_utils.AttributeModifier

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

AttributeModifier(name, value, opType)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "opType", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** XML and Game Configuration

### items.params_utils.AttributeModifier._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.params_utils.AttributeModifier"
}

**Additional Topics:** XML and Game Configuration

### items.params_utils.AttributeModifier._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new AttributeModifier object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.params_utils.AttributeModifier"
}

**Additional Topics:** XML and Game Configuration

### items.params_utils.AttributeModifier._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new AttributeModifier object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.params_utils.AttributeModifier"
}

**Additional Topics:** XML and Game Configuration

### items.params_utils.AttributeModifier.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.params_utils.AttributeModifier"
}

**Additional Topics:** XML and Game Configuration

### items.params_utils.AttributeModifier.opType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.params_utils.AttributeModifier"
}

**Additional Topics:** XML and Game Configuration

### items.params_utils.AttributeModifier.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.params_utils.AttributeModifier"
}

**Additional Topics:** XML and Game Configuration

### items.params_utils.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.params_utils.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### items.params_utils.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.params_utils.IS_LOAD_GLOSSARY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.params_utils.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.params_utils.OverheatGunParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "coolingPerSecFactor", 
    "getDefaultMechanicsMiscAttributes", 
    "isActiveMechanics", 
    "tempOverheatOffThreshold", 
    "tempOverheatOnThreshold", 
    "tempOverheatWarnThreshold"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.params_utils.OverheatGunParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.params_utils.OverheatGunParams"
}

### items.params_utils.OverheatGunParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.params_utils.OverheatGunParams"
}

### items.params_utils.OverheatGunParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.params_utils.OverheatGunParams"
}

**Additional Topics:** XML and Game Configuration

### items.params_utils.OverheatGunParams.isActiveMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.params_utils.OverheatGunParams"
}

### items.params_utils.TemperatureGunParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "coolingDelay", 
    "coolingPerSec", 
    "getDefaultMechanicsMiscAttributes", 
    "heatingPerShot", 
    "maxTemperature", 
    "thermalStates"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.params_utils.TemperatureGunParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.params_utils.TemperatureGunParams"
}

### items.params_utils.TemperatureGunParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.params_utils.TemperatureGunParams"
}

### items.params_utils.TemperatureGunParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.params_utils.TemperatureGunParams"
}

**Additional Topics:** XML and Game Configuration

### items.params_utils.TemperatureGunParams.maxTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.params_utils.TemperatureGunParams"
}

### items.params_utils.convertModifiersList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modifiersList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.params_utils.extractModifier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modifiers, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.params_utils.getHeatedAimingTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (aimingTime, descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy

### items.params_utils.getHeatedShotDispersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shotDispersion, descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy

### items.params_utils.getTemperatureModifier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr, modifierName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.params_utils.getTemperatureRateOfFire

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.params_utils.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.params_utils.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

## Relationships

- items.params_utils.AttributeModifier - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.params_utils.AttributeModifier - **DECLARES_PROPERTY** -> items.params_utils.AttributeModifier.name (Runtime property descriptor)
- items.params_utils.AttributeModifier - **DECLARES_METHOD** -> items.params_utils.AttributeModifier._make (Runtime class dictionary)
- items.params_utils.AttributeModifier - **DECLARES_PROPERTY** -> items.params_utils.AttributeModifier.value (Runtime property descriptor)
- items.params_utils.AttributeModifier - **DECLARES_METHOD** -> items.params_utils.AttributeModifier._replace (Runtime class dictionary)
- items.params_utils.AttributeModifier - **DECLARES_PROPERTY** -> items.params_utils.AttributeModifier.opType (Runtime property descriptor)
- items.params_utils.AttributeModifier - **DECLARES_METHOD** -> items.params_utils.AttributeModifier._asdict (Runtime class dictionary)
- items.params_utils.OverheatGunParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.params_utils.OverheatGunParams - **DECLARES_METHOD** -> items.params_utils.OverheatGunParams._applyMechanicsAttrs (Runtime class dictionary)
- items.params_utils.OverheatGunParams - **DECLARES_METHOD** -> items.params_utils.OverheatGunParams._readMechanicsParams (Runtime class dictionary)
- items.params_utils.OverheatGunParams - **DECLARES_METHOD** -> items.params_utils.OverheatGunParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.params_utils.OverheatGunParams - **DECLARES_METHOD** -> items.params_utils.OverheatGunParams.isActiveMechanics (Runtime class dictionary)
- items.params_utils.TemperatureGunParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.params_utils.TemperatureGunParams - **DECLARES_METHOD** -> items.params_utils.TemperatureGunParams._applyMechanicsAttrs (Runtime class dictionary)
- items.params_utils.TemperatureGunParams - **DECLARES_PROPERTY** -> items.params_utils.TemperatureGunParams.maxTemperature (Runtime property descriptor)
- items.params_utils.TemperatureGunParams - **DECLARES_METHOD** -> items.params_utils.TemperatureGunParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.params_utils.TemperatureGunParams - **DECLARES_METHOD** -> items.params_utils.TemperatureGunParams._readMechanicsParams (Runtime class dictionary)
- items.params_utils - **IMPORTS** -> typing (Runtime module namespace reference)