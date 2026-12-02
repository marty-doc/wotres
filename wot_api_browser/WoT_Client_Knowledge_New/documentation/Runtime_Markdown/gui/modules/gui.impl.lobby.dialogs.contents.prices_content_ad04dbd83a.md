# gui.impl.lobby.dialogs.contents.prices_content

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dialogs.contents.prices_content
- **Objects:** 27
- **Updated:** 2026-12-02 11:11:47

## Objects

### gui.impl.lobby.dialogs.contents.prices_content

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dialogs/contents/prices_content.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DialogContent", 
    "DialogPricesContent", 
    "DialogPricesContentModel", 
    "DialogPricesTooltip", 
    "R", 
    "ViewSettings"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_DialogPricesContent__iconAdditionalCost", 
    "_DialogPricesContent__iconMainCost", 
    "_DialogPricesContent__labelAdditionalCost", 
    "_DialogPricesContent__labelMainCost", 
    "_DialogPricesContent__labelTotalCost", 
    "_DialogPricesContent__totalCost", 
    "_DialogPricesContent__valueAdditionalCost", 
    "_DialogPricesContent__valueMainCost", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "createToolTipContent", 
    "setData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogContent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valueMainCost, iconMainCost, labelMainCost, valueAdditionalCost, iconAdditionalCost, labelAdditionalCost, totalCost, labelTotalCost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getHasAdditionalCost", 
    "getTooltipId", 
    "getValueAdditionalType", 
    "getValueMainType", 
    "setHasAdditionalCost", 
    "setTooltipId", 
    "valueAdditional", 
    "valueMain"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getHasAdditionalCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getValueAdditionalType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getValueMainType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.setHasAdditionalCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.valueAdditional

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.valueMain

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "setData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valueMainCost, iconMainCost, labelMainCost, valueAdditionalCost, iconAdditionalCost, labelAdditionalCost, totalCost, labelTotalCost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip"
}

### gui.impl.lobby.dialogs.contents.prices_content.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.ViewSettings"
}

## Relationships

- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getHasAdditionalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getTooltipId (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.setHasAdditionalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getValueMainType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.valueMain (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.valueAdditional (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getValueAdditionalType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.setTooltipId (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent - **INHERITS** -> gui.impl.pub.dialog_window.DialogContent (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent.setData (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip.setData (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)