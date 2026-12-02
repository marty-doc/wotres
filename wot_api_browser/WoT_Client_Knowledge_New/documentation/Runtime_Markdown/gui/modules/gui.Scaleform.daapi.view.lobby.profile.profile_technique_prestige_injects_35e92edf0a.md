# gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects
- **Objects:** 39
- **Updated:** 2026-12-02 11:01:46

## Objects

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_technique_prestige_injects.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CommonPrestigeInject", 
    "IGlobalListener", 
    "InjectComponentAdaptor", 
    "PrestigeProfileTechniqueEmblemView", 
    "PrestigeProfileTechniqueView", 
    "ProfileTechniquePrestigeEmblemInject", 
    "ProfileTechniquePrestigeInject", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_makeInjectView", 
    "setDatabaseID", 
    "setSelectedVehicleIntCD"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject.setDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject.setSelectedVehicleIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor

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

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._addInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._createInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._destroyInjected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._injectView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._removeInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.getInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.isFlashComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.unregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView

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
    "_createViewSettings", 
    "_updateModel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView._createViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createViewSettings", 
    "_updateModel", 
    "createToolTipContent", 
    "setDatabaseID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView._createViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView.setDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeEmblemInject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeEmblemInject._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeEmblemInject"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeInject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeInject._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeInject"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeInject - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeInject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeInject._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView - **INHERITS** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView.setDatabaseID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView.createToolTipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView._updateModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueView._createViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject.setDatabaseID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject.setSelectedVehicleIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView - **INHERITS** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView._createViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.PrestigeProfileTechniqueEmblemView._updateModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **INHERITS** -> gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeEmblemInject - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.CommonPrestigeInject (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeEmblemInject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.ProfileTechniquePrestigeEmblemInject._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_technique_prestige_injects.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)