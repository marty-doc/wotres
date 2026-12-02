# gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor
- **Objects:** 35
- **Updated:** 2026-12-02 11:02:11

## Objects

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view_adaptor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AmmunitionSetupViewAdaptor", 
    "HangarAmmunitionSetupView", 
    "IHangarGuiController", 
    "InjectComponentAdaptor", 
    "absolute_import", 
    "collectAmmunitionSetupView", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.AmmunitionSetupViewAdaptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_AmmunitionSetupViewAdaptor__hangarGuiCtrl", 
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.AmmunitionSetupViewAdaptor._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.AmmunitionSetupViewAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_HangarAmmunitionSetupView__getTankSetupBuilder", 
    "_HangarAmmunitionSetupView__onWotPlusDataChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionPanel", 
    "_createMainTankSetup", 
    "_createOptionalDevicesAssistantPanel", 
    "_finalize", 
    "_initialize", 
    "_wotPlusController"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._HangarAmmunitionSetupView__getTankSetupBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._HangarAmmunitionSetupView__onWotPlusDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabledVal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._createAmmunitionPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._createMainTankSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._createOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._addInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._createInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._destroyInjected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._injectView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._removeInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.getInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.isFlashComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.unregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.collectAmmunitionSetupView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewAlias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.sfController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **INHERITS** -> gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.AmmunitionSetupViewAdaptor - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.AmmunitionSetupViewAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.AmmunitionSetupViewAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView - **INHERITS** -> gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._createMainTankSetup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._HangarAmmunitionSetupView__getTankSetupBuilder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._createAmmunitionPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._HangarAmmunitionSetupView__onWotPlusDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._initialize (Runtime class dictionary)