# fun_random.gui.feature

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.feature
- **Objects:** 4
- **Updated:** 2026-12-02 10:59:23

## Objects

### fun_random.gui.feature

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "absolute_import", 
    "configs", 
    "fun_constants", 
    "fun_sounds", 
    "initConfigurationsCache", 
    "models", 
    "registerFunRandomFeature", 
    "registerFunRandomSubModes", 
    "sub_modes", 
    "sub_systems", 
    "util"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.feature.initConfigurationsCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface, XML and Game Configuration

### fun_random.gui.feature.registerFunRandomFeature

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.feature.registerFunRandomSubModes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

## Relationships

- fun_random.gui.feature - **IMPORTS** -> fun_random.gui.feature.models (Runtime module namespace reference)
- fun_random.gui.feature - **IMPORTS** -> fun_random.gui.feature.util (Runtime module namespace reference)
- fun_random.gui.feature - **IMPORTS** -> fun_random.gui.feature.fun_constants (Runtime module namespace reference)
- fun_random.gui.feature - **IMPORTS** -> fun_random.gui.feature.fun_sounds (Runtime module namespace reference)
- fun_random.gui.feature - **IMPORTS** -> fun_random.gui.feature.configs (Runtime module namespace reference)
- fun_random.gui.feature - **IMPORTS** -> fun_random.gui.feature.sub_modes (Runtime module namespace reference)
- fun_random.gui.feature - **IMPORTS** -> fun_random.gui.feature.sub_systems (Runtime module namespace reference)