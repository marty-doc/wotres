# blueprints.FragmentTypes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/blueprints.FragmentTypes
- **Objects:** 55
- **Updated:** 2026-12-02 10:57:51

## Objects

### blueprints.FragmentTypes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/blueprints/FragmentTypes.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BlueprintFragment", 
    "BlueprintTypes", 
    "BlueprintsException", 
    "ITEM_TYPES", 
    "IntelligenceDataFragment", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "NationalBlueprintFragment", 
    "VehicleBlueprintFragment", 
    "_LEGACY_SENTINEL_VEHICLE_ID", 
    "_NATION_IDS", 
    "_NO_NATION_ID", 
    "_getFragmentSpecs", 
    "_makeIntCompDescr", 
    "absolute_import", 
    "fromIntFragmentCD", 
    "g_cache", 
    "getAllResearchableVehicles", 
    "getFragmentSpecs", 
    "getFragmentType", 
    "isSimilar", 
    "isUniversalFragment", 
    "isValidFragment", 
    "isValidFragmentType", 
    "long", 
    "lru_cache", 
    "nations", 
    "normalizeFragment", 
    "round_py2_style", 
    "toIntFragmentCD", 
    "typing", 
    "upgradeLegacyFragmentCD", 
    "vehicles", 
    "wchoices"
  ]
}

### blueprints.FragmentTypes.BlueprintFragment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FTYPE", 
    "decayExtraFragments", 
    "fromIntFragmentCD", 
    "getRequiredFragmentCounts", 
    "getRequiredIntelligenceDataCounts", 
    "getXPValueForFragments", 
    "isUniversal", 
    "makeIntCompDescr", 
    "nationID", 
    "total", 
    "vehTypeCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### blueprints.FragmentTypes.BlueprintFragment.decayExtraFragments

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.fromIntFragmentCD

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.getRequiredFragmentCounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.getRequiredIntelligenceDataCounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.getXPValueForFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.isUniversal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.makeIntCompDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintTypes

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### blueprints.FragmentTypes.BlueprintsException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### blueprints.FragmentTypes.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### blueprints.FragmentTypes.IntelligenceDataFragment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FTYPE", 
    "isUniversal", 
    "nationID"
  ], 
  "bases": [
    "blueprints.FragmentTypes.BlueprintFragment"
  ]
}

### blueprints.FragmentTypes.IntelligenceDataFragment.isUniversal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.IntelligenceDataFragment"
}

### blueprints.FragmentTypes.IntelligenceDataFragment.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "blueprints.FragmentTypes.IntelligenceDataFragment"
}

### blueprints.FragmentTypes.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### blueprints.FragmentTypes.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### blueprints.FragmentTypes.NationalBlueprintFragment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FTYPE", 
    "fromNation", 
    "isUniversal"
  ], 
  "bases": [
    "blueprints.FragmentTypes.BlueprintFragment"
  ]
}

### blueprints.FragmentTypes.NationalBlueprintFragment.fromNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.NationalBlueprintFragment"
}

### blueprints.FragmentTypes.NationalBlueprintFragment.isUniversal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.NationalBlueprintFragment"
}

### blueprints.FragmentTypes.VehicleBlueprintFragment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "FTYPE", 
    "_VehicleBlueprintFragment__getNationalRequiredOptions", 
    "asIntelligenceDataCD", 
    "asNationalCD", 
    "decayExtraFragments", 
    "decays", 
    "fromVehicleType", 
    "getRequiredFragmentCounts", 
    "getRequiredIntelligenceDataCounts", 
    "getXPValueForFragments", 
    "nationalRequiredOptions", 
    "progressPerFragment", 
    "require"
  ], 
  "bases": [
    "blueprints.FragmentTypes.BlueprintFragment"
  ]
}

**Additional Topics:** Vehicles

### blueprints.FragmentTypes.VehicleBlueprintFragment._VehicleBlueprintFragment__getNationalRequiredOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

**Additional Topics:** Vehicles

### blueprints.FragmentTypes.VehicleBlueprintFragment.asIntelligenceDataCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

**Additional Topics:** Vehicles

### blueprints.FragmentTypes.VehicleBlueprintFragment.asNationalCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

**Additional Topics:** Vehicles

### blueprints.FragmentTypes.VehicleBlueprintFragment.decayExtraFragments

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

**Additional Topics:** Vehicles

### blueprints.FragmentTypes.VehicleBlueprintFragment.fromVehicleType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

**Additional Topics:** Vehicles

### blueprints.FragmentTypes.VehicleBlueprintFragment.getRequiredFragmentCounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

**Additional Topics:** Vehicles

### blueprints.FragmentTypes.VehicleBlueprintFragment.getRequiredIntelligenceDataCounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

**Additional Topics:** Vehicles

### blueprints.FragmentTypes.VehicleBlueprintFragment.getXPValueForFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

**Additional Topics:** Vehicles

### blueprints.FragmentTypes._LEGACY_SENTINEL_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

255

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### blueprints.FragmentTypes._NO_NATION_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### blueprints.FragmentTypes._getFragmentSpecs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes._makeIntCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.fromIntFragmentCD

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.g_cache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_g_cache__cfg", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "blueprints.g_cache"
}

### blueprints.FragmentTypes.getAllResearchableVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Vehicles

### blueprints.FragmentTypes.getFragmentSpecs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.getFragmentType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ifragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.isSimilar

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.isUniversalFragment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maybeFragment)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.isValidFragment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maybeFragment, defaultUnlocks)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.isValidFragmentType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maybeFragment)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### blueprints.FragmentTypes.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.long"
}

### blueprints.FragmentTypes.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.long"
}

### blueprints.FragmentTypes.lru_cache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maxsize=100, typed=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.normalizeFragment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### blueprints.FragmentTypes.toIntFragmentCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragment)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.upgradeLegacyFragmentCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ifragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.FragmentTypes.wchoices

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ncounts", 
    "nseq"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### blueprints.FragmentTypes.wchoices.ncounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.wchoices"
}

### blueprints.FragmentTypes.wchoices.nseq

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentTypes.wchoices"
}

## Relationships

- blueprints.FragmentTypes.IntelligenceDataFragment - **INHERITS** -> blueprints.FragmentTypes.BlueprintFragment (Runtime class __bases__)
- blueprints.FragmentTypes.IntelligenceDataFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.IntelligenceDataFragment.isUniversal (Runtime class dictionary)
- blueprints.FragmentTypes.IntelligenceDataFragment - **DECLARES_PROPERTY** -> blueprints.FragmentTypes.IntelligenceDataFragment.nationID (Runtime property descriptor)
- blueprints.FragmentTypes.BlueprintsException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- blueprints.FragmentTypes.BlueprintFragment - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- blueprints.FragmentTypes.BlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.BlueprintFragment.isUniversal (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.BlueprintFragment.makeIntCompDescr (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.BlueprintFragment.getRequiredFragmentCounts (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.BlueprintFragment.fromIntFragmentCD (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.BlueprintFragment.decayExtraFragments (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.BlueprintFragment.getXPValueForFragments (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment - **DECLARES_PROPERTY** -> blueprints.FragmentTypes.BlueprintFragment.nationID (Runtime property descriptor)
- blueprints.FragmentTypes.BlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.BlueprintFragment.getRequiredIntelligenceDataCounts (Runtime class dictionary)
- blueprints.FragmentTypes - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- blueprints.FragmentTypes.VehicleBlueprintFragment - **INHERITS** -> blueprints.FragmentTypes.BlueprintFragment (Runtime class __bases__)
- blueprints.FragmentTypes.VehicleBlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.VehicleBlueprintFragment._VehicleBlueprintFragment__getNationalRequiredOptions (Runtime class dictionary)
- blueprints.FragmentTypes.VehicleBlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.VehicleBlueprintFragment.getRequiredFragmentCounts (Runtime class dictionary)
- blueprints.FragmentTypes.VehicleBlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.VehicleBlueprintFragment.fromVehicleType (Runtime class dictionary)
- blueprints.FragmentTypes.VehicleBlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.VehicleBlueprintFragment.decayExtraFragments (Runtime class dictionary)
- blueprints.FragmentTypes.VehicleBlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.VehicleBlueprintFragment.getXPValueForFragments (Runtime class dictionary)
- blueprints.FragmentTypes.VehicleBlueprintFragment - **DECLARES_PROPERTY** -> blueprints.FragmentTypes.VehicleBlueprintFragment.asNationalCD (Runtime property descriptor)
- blueprints.FragmentTypes.VehicleBlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.VehicleBlueprintFragment.getRequiredIntelligenceDataCounts (Runtime class dictionary)
- blueprints.FragmentTypes.VehicleBlueprintFragment - **DECLARES_PROPERTY** -> blueprints.FragmentTypes.VehicleBlueprintFragment.asIntelligenceDataCD (Runtime property descriptor)
- blueprints.FragmentTypes.NationalBlueprintFragment - **INHERITS** -> blueprints.FragmentTypes.BlueprintFragment (Runtime class __bases__)
- blueprints.FragmentTypes.NationalBlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.NationalBlueprintFragment.isUniversal (Runtime class dictionary)
- blueprints.FragmentTypes.NationalBlueprintFragment - **DECLARES_METHOD** -> blueprints.FragmentTypes.NationalBlueprintFragment.fromNation (Runtime class dictionary)
- blueprints.FragmentTypes - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.g_cache (Instance found in module global namespace)
- blueprints.FragmentTypes - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- blueprints.FragmentTypes.wchoices - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- blueprints.FragmentTypes.wchoices - **DECLARES_METHOD** -> blueprints.FragmentTypes.wchoices.ncounts (Runtime class dictionary)
- blueprints.FragmentTypes.wchoices - **DECLARES_METHOD** -> blueprints.FragmentTypes.wchoices.nseq (Runtime class dictionary)
- blueprints.FragmentTypes.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- blueprints.FragmentTypes.long - **DECLARES_METHOD** -> blueprints.FragmentTypes.long.conjugate (Runtime class dictionary)
- blueprints.FragmentTypes.long - **DECLARES_METHOD** -> blueprints.FragmentTypes.long.bit_length (Runtime class dictionary)
- blueprints.FragmentTypes - **IMPORTS** -> nations (Runtime module namespace reference)
- blueprints.FragmentTypes - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- blueprints.FragmentTypes - **IMPORTS** -> typing (Runtime module namespace reference)