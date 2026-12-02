# gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category
- **Objects:** 50
- **Updated:** 2026-12-02 11:09:06

## Objects

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/personal_reserves/disabled_category.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CategoryType", 
    "DisabledCategory", 
    "Enum", 
    "ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.CategoryType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLAN", 
    "EVENT", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.CategoryType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.CategoryType"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCategoryType", 
    "getIsDisabled", 
    "setCategoryType", 
    "setIsDisabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory.getCategoryType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory.setCategoryType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

## Relationships

- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory.getCategoryType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory.setIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory.getIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.DisabledCategory.setCategoryType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.Enum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.CategoryType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.CategoryType - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category.CategoryType._member_type_ (Runtime class dictionary)