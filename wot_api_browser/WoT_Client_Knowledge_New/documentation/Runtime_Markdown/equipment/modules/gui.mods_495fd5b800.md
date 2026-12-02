# gui.mods

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.mods
- **Objects:** 14
- **Updated:** 2026-12-02 11:14:38

## Objects

### gui.mods

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mods/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "ResMgr", 
    "_MOD_NAME_POSTFIX", 
    "_callModMethod", 
    "_findValidMODs", 
    "_isValidMOD", 
    "_mods", 
    "fini", 
    "forEach", 
    "importlib", 
    "init", 
    "mod_m_auto_repair", 
    "mod_m_beams_enemy_guns", 
    "mod_m_destruction_markers", 
    "mod_m_showtracer_sphere2", 
    "mod_m_tank_visual_minimal", 
    "mod_m_team_alive_filter", 
    "mod_m_team_sphere_with_marker", 
    "mod_m_vegetation_cleaner", 
    "mod_mring_xray50m", 
    "mod_msixth_sense_10_seconds", 
    "mod_target_lock_v2_3", 
    "mod_tcpserver", 
    "sendEvent", 
    "string"
  ]
}

**Additional Topics:** User Interface

### gui.mods.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.mods.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.mods.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.mods.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.mods._MOD_NAME_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

.pyc

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.mods._callModMethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mod, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.mods._findValidMODs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path=, package=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods._isValidMOD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scriptName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.forEach

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function, sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.sendEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.mods - **IMPORTS** -> gui.mods.mod_msixth_sense_10_seconds (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> string (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> gui.mods.mod_m_vegetation_cleaner (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> gui.mods.mod_tcpserver (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> gui.mods.mod_m_tank_visual_minimal (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> gui.mods.mod_m_destruction_markers (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> importlib (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> gui.mods.mod_mring_xray50m (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> gui.mods.mod_m_team_sphere_with_marker (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> gui.mods.mod_m_team_alive_filter (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> gui.mods.mod_m_auto_repair (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> gui.mods.mod_m_showtracer_sphere2 (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> gui.mods.mod_target_lock_v2_3 (Runtime module namespace reference)
- gui.mods - **IMPORTS** -> gui.mods.mod_m_beams_enemy_guns (Runtime module namespace reference)