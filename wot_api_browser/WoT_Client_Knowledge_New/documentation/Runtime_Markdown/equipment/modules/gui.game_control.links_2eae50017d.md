# gui.game_control.links

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.links
- **Objects:** 10
- **Updated:** 2026-12-02 11:05:21

## Objects

### gui.game_control.links

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/links.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "LOG_ERROR", 
    "URLMacros", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "macroses", 
    "re"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.links.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.links.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.links.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links.URLMacros"
}

**Additional Topics:** User Interface

### gui.game_control.links.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links.URLMacros"
}

**Additional Topics:** User Interface

### gui.game_control.links.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links.URLMacros"
}

**Additional Topics:** User Interface

### gui.game_control.links.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links.URLMacros"
}

**Additional Topics:** User Interface

### gui.game_control.links.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links.URLMacros"
}

**Additional Topics:** User Interface

### gui.game_control.links.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.links.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.game_control.links - **IMPORTS** -> re (Runtime module namespace reference)
- gui.game_control.links - **IMPORTS** -> gui.macroses (Runtime module namespace reference)
- gui.game_control.links.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.links.URLMacros - **DECLARES_METHOD** -> gui.game_control.links.URLMacros.parse (Runtime class dictionary)
- gui.game_control.links.URLMacros - **DECLARES_METHOD** -> gui.game_control.links.URLMacros.clear (Runtime class dictionary)
- gui.game_control.links.URLMacros - **DECLARES_METHOD** -> gui.game_control.links.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.game_control.links.URLMacros - **DECLARES_METHOD** -> gui.game_control.links.URLMacros.hasMarcos (Runtime class dictionary)
- gui.game_control.links.URLMacros - **DECLARES_METHOD** -> gui.game_control.links.URLMacros._replace (Runtime class dictionary)