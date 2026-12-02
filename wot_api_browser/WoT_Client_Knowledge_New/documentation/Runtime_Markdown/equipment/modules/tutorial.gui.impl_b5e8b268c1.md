# tutorial.gui.impl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.gui.impl
- **Objects:** 17
- **Updated:** 2026-12-02 11:23:10

## Objects

### tutorial.gui.impl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/gui/impl/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "WulfGuiImpl", 
    "absolute_import", 
    "effects", 
    "gui_impl"
  ]
}

**Additional Topics:** User Interface

### tutorial.gui.impl.WulfGuiImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_FORCE_PROXIED_TRIGGERS", 
    "_PROXIED_TRIGGERS", 
    "_SUPPORTED_EFFECTS", 
    "_SUPPORTED_TRIGGERS", 
    "_WulfGuiImpl__onComponentDisposed", 
    "_WulfGuiImpl__onComponentFound", 
    "_WulfGuiImpl__onEffectCompleted", 
    "_WulfGuiImpl__onTriggerActivated", 
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "tutorial.gui.IGuiImpl"
  ]
}

**Additional Topics:** User Interface

### tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onComponentDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** User Interface, Entities and Components

### tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onComponentFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** User Interface, Entities and Components

### tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onEffectCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** User Interface

### tutorial.gui.impl.WulfGuiImpl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** User Interface

### tutorial.gui.impl.WulfGuiImpl.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** User Interface

### tutorial.gui.impl.WulfGuiImpl.hideEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.gui.impl.WulfGuiImpl.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** User Interface

### tutorial.gui.impl.WulfGuiImpl.setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** User Interface

### tutorial.gui.impl.WulfGuiImpl.setDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** User Interface

### tutorial.gui.impl.WulfGuiImpl.setSystemEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** User Interface, Platform and System Integration

### tutorial.gui.impl.WulfGuiImpl.setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** User Interface

### tutorial.gui.impl.WulfGuiImpl.setViewCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewUniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** User Interface

### tutorial.gui.impl.WulfGuiImpl.showEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.gui.impl.WulfGuiImpl.supportedViewTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

**Additional Topics:** User Interface

## Relationships

- tutorial.gui.impl.WulfGuiImpl - **INHERITS** -> tutorial.gui.IGuiImpl (Runtime class __bases__)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onEffectCompleted (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onComponentFound (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onComponentDisposed (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.gui.impl.WulfGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui.impl - **IMPORTS** -> tutorial.gui.impl.effects (Runtime module namespace reference)
- tutorial.gui.impl - **IMPORTS** -> tutorial.gui.impl.gui_impl (Runtime module namespace reference)