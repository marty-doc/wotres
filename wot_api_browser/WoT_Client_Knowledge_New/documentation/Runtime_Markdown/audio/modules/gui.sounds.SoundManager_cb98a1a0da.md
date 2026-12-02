# gui.sounds.SoundManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.sounds.SoundManager
- **Objects:** 17
- **Updated:** 2026-12-02 11:17:36

## Objects

### gui.sounds.SoundManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/sounds/SoundManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GuiSoundsLoader", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "SoundGroups", 
    "SoundManager", 
    "SoundManagerMeta", 
    "_logger", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.SoundManager.GuiSoundsLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CONTROLS", 
    "CONTROLS_DEFAULT", 
    "CONTROLS_OVERRIDES", 
    "CONTROLS_SCHEMAS", 
    "EFFECTS", 
    "SCHEMA_GROUPS", 
    "SCHEMA_SOUNDS", 
    "XML_PATH", 
    "_GuiSoundsLoader__readControlsSounds", 
    "_GuiSoundsLoader__readEffectsSounds", 
    "getControlSound", 
    "getEffectSound", 
    "load"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.sounds.SoundManager.GuiSoundsLoader._GuiSoundsLoader__readControlsSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.sounds.SoundManager.GuiSoundsLoader._GuiSoundsLoader__readEffectsSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables, User Interface

### gui.sounds.SoundManager.GuiSoundsLoader.getControlSound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.sounds.SoundManager.GuiSoundsLoader.getEffectSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables, User Interface

### gui.sounds.SoundManager.GuiSoundsLoader.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.sounds.SoundManager.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.sounds.SoundManager.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.SoundManager.SoundManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_populate", 
    "playControlSound", 
    "playEffectSound", 
    "soundEventHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.SoundManagerMeta.SoundManagerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.SoundManager.SoundManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.SoundManager.SoundManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.SoundManager.SoundManager.playControlSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, eventType, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.SoundManager.SoundManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.SoundManager.SoundManager.playEffectSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.SoundManager.SoundManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### gui.sounds.SoundManager.SoundManager.soundEventHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundsTypeSection, state, eventType, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.SoundManager.SoundManager"
}

**Additional Topics:** Events and Handlers

### gui.sounds.SoundManager.SoundManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "soundEventHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.SoundManager.SoundManagerMeta.soundEventHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, state, type, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.SoundManager.SoundManagerMeta"
}

**Additional Topics:** Events and Handlers

### gui.sounds.SoundManager._logger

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
      "type": "BWLogging.BWLogger"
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

- gui.sounds.SoundManager - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.sounds.SoundManager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.sounds.SoundManager.SoundManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.sounds.SoundManager.SoundManagerMeta - **DECLARES_METHOD** -> gui.sounds.SoundManager.SoundManagerMeta.soundEventHandler (Runtime class dictionary)
- gui.sounds.SoundManager - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.sounds.SoundManager.GuiSoundsLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.SoundManager.GuiSoundsLoader - **DECLARES_METHOD** -> gui.sounds.SoundManager.GuiSoundsLoader.load (Runtime class dictionary)
- gui.sounds.SoundManager.GuiSoundsLoader - **DECLARES_METHOD** -> gui.sounds.SoundManager.GuiSoundsLoader._GuiSoundsLoader__readEffectsSounds (Runtime class dictionary)
- gui.sounds.SoundManager.GuiSoundsLoader - **DECLARES_METHOD** -> gui.sounds.SoundManager.GuiSoundsLoader._GuiSoundsLoader__readControlsSounds (Runtime class dictionary)
- gui.sounds.SoundManager.GuiSoundsLoader - **DECLARES_METHOD** -> gui.sounds.SoundManager.GuiSoundsLoader.getEffectSound (Runtime class dictionary)
- gui.sounds.SoundManager.GuiSoundsLoader - **DECLARES_METHOD** -> gui.sounds.SoundManager.GuiSoundsLoader.getControlSound (Runtime class dictionary)
- gui.sounds.SoundManager.SoundManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.SoundManagerMeta.SoundManagerMeta (Runtime class __bases__)
- gui.sounds.SoundManager.SoundManager - **DECLARES_METHOD** -> gui.sounds.SoundManager.SoundManager._populate (Runtime class dictionary)
- gui.sounds.SoundManager.SoundManager - **DECLARES_METHOD** -> gui.sounds.SoundManager.SoundManager.soundEventHandler (Runtime class dictionary)
- gui.sounds.SoundManager.SoundManager - **DECLARES_METHOD** -> gui.sounds.SoundManager.SoundManager.playControlSound (Runtime class dictionary)
- gui.sounds.SoundManager.SoundManager - **DECLARES_METHOD** -> gui.sounds.SoundManager.SoundManager.playEffectSound (Runtime class dictionary)