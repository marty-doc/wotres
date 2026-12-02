# last_stand.gui.impl.lobby.widgets.bundle_card

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.widgets.bundle_card
- **Objects:** 45
- **Updated:** 2026-12-02 11:21:08

## Objects

### last_stand.gui.impl.lobby.widgets.bundle_card

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/bundle_card.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BundleCard", 
    "BundleCardModel", 
    "ILSShopController", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "showLSShopBundle"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BundleCard__fillModel", 
    "_BundleCard__onBundlesUpdated", 
    "_BundleCard__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "lsShopCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard._BundleCard__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard._BundleCard__onBundlesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard._BundleCard__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getDescriptionKey", 
    "getId", 
    "onClick", 
    "setDescriptionKey", 
    "setId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel.getDescriptionKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel.setDescriptionKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "checkIsEnoughBundles", 
    "getBundleByID", 
    "getProgressPointsInBundle", 
    "getPurchaseCount", 
    "isEnabled", 
    "keyBundles", 
    "onBundlesUpdated", 
    "onShopSettingsUpdated", 
    "purchaseBundle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.checkIsEnoughBundles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.getBundleByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.getProgressPointsInBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.getPurchaseCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController"
}

**Additional Topics:** Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.keyBundles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.purchaseBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, int)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController"
}

**Additional Topics:** Store and Purchases

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent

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

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.bundle_card.showLSShopBundle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

## Relationships

- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard._BundleCard__onBundlesUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard._BundleCard__fillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.BundleCard._BundleCard__onClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel.getId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel.getDescriptionKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel.setDescriptionKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.BundleCardModel.setId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.getProgressPointsInBundle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.purchaseBundle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.getBundleByID (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.getPurchaseCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.checkIsEnoughBundles (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.bundle_card.ILSShopController.keyBundles (Runtime class dictionary)