# gui.impl.lobby.account_dashboard.features.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.account_dashboard.features.base
- **Objects:** 9
- **Updated:** 2026-12-02 11:10:22

## Objects

### gui.impl.lobby.account_dashboard.features.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_dashboard/features/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FeatureItem", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.base.FeatureItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_fillModel", 
    "createPopOverContent", 
    "createToolTipContent", 
    "fill", 
    "finalize", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.base.FeatureItem._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.base.FeatureItem.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.base.FeatureItem.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.base.FeatureItem.fill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.base.FeatureItem.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.base.FeatureItem.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.account_dashboard.features.base.FeatureItem.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.account_dashboard.features.base.FeatureItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base - **IMPORTS** -> typing (Runtime module namespace reference)