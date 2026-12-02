# last_stand.gui.shared.gui_items.processors.plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.shared.gui_items.processors.plugins
- **Objects:** 8
- **Updated:** 2026-12-02 11:21:36

## Objects

### last_stand.gui.shared.gui_items.processors.plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/shared/gui_items/processors/plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CheckArtefact", 
    "SyncValidator", 
    "absolute_import", 
    "makeError", 
    "makeSuccess"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.plugins.CheckArtefact

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.plugins.CheckArtefact._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.plugins.CheckArtefact"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### last_stand.gui.shared.gui_items.processors.plugins.SyncValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.plugins.SyncValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.plugins.SyncValidator"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Security and Validation

### last_stand.gui.shared.gui_items.processors.plugins.SyncValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.plugins.SyncValidator"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Security and Validation

### last_stand.gui.shared.gui_items.processors.plugins.makeError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.plugins.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- last_stand.gui.shared.gui_items.processors.plugins.SyncValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.plugins.SyncValidator - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.plugins.SyncValidator._validate (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.plugins.SyncValidator - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.plugins.SyncValidator.validate (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.plugins.CheckArtefact - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.plugins.CheckArtefact - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.plugins.CheckArtefact._validate (Runtime class dictionary)