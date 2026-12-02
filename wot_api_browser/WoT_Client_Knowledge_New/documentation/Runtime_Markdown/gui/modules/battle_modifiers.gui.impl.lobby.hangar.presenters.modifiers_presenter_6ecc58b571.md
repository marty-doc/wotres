# battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter
- **Objects:** 34
- **Updated:** 2026-12-02 10:57:29

## Objects

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/hangar/presenters/modifiers_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ModifiersHangarViewModel", 
    "ModifiersPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "fillStringsArray", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getModifiersDomains", 
    "getModifiersDomainsType", 
    "setModifiersDomains"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel.getModifiersDomains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel.getModifiersDomainsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel.setModifiersDomains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ModifiersPresenter__invalidateModifiersDomains", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_updateData", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter._ModifiersPresenter__invalidateModifiersDomains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifiersDomains)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Security and Validation

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.fillStringsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strings, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

## Relationships

- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter._onLoading (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter._updateData (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter._ModifiersPresenter__invalidateModifiersDomains (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter.getModifiersDataProvider (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel.setModifiersDomains (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel._initialize (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel.getModifiersDomainsType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel - **DECLARES_METHOD** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel.getModifiersDomains (Runtime class dictionary)