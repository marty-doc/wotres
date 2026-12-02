# comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider
- **Objects:** 18
- **Updated:** 2026-12-02 10:58:33

## Objects

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_modifiers_data_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Any", 
    "Comp7CoreModifiersDataProvider", 
    "Comp7CoreSubModifiers", 
    "GameplayImpact", 
    "List", 
    "ModifiersDataProvider", 
    "Tuple", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_domain", 
    "_readClientDomain", 
    "isHiddenModifier"
  ], 
  "bases": [
    "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider._readClientDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider.isHiddenModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreSubModifiers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7CoreSubModifiers__subModesProviders", 
    "providers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreSubModifiers.providers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreSubModifiers"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.GameplayImpact

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "HIDDEN", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "NEGATIVE", 
    "POSITIVE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.List"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ModifiersDataProvider__domains", 
    "_ModifiersDataProvider__modifiers", 
    "_ModifiersDataProvider__modifiersByDomain", 
    "_readClientDomain", 
    "getDomainModifiers", 
    "getDomains", 
    "getModifiers", 
    "isHiddenModifier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider._readClientDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.getDomainModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, domain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.getDomains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.getModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.isHiddenModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Tuple"
}

**Additional Topics:** User Interface

## Relationships

- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreSubModifiers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreSubModifiers - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreSubModifiers.providers (Runtime property descriptor)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Tuple - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Tuple._gorg (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider - **INHERITS** -> battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider._readClientDomain (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.List - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.List._gorg (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.GameplayImpact - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.getDomains (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.getModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.getDomainModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider._readClientDomain (Runtime class dictionary)