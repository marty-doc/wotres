# gui.hangar_presets.obsolete.hangar_gui_sf_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.hangar_presets.obsolete.hangar_gui_sf_controller
- **Objects:** 20
- **Updated:** 2026-12-02 11:05:57

## Objects

### gui.hangar_presets.obsolete.hangar_gui_sf_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_presets/obsolete/hangar_gui_sf_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HangarGuiScaleformController", 
    "IHangarGuiController", 
    "hasCurrentPreset", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_HangarGuiScaleformController__getChangeableComponents", 
    "currentPresetGetter", 
    "fini", 
    "getCurrentPreset", 
    "holdHangar", 
    "isComponentAvailable", 
    "releaseHangar", 
    "updateChangeableComponents", 
    "updateComponentsVisibility"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHangarGuiScaleformController"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController._HangarGuiScaleformController__getChangeableComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hangarGuiSfCtrl, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.currentPresetGetter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.getCurrentPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.holdHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hangar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.isComponentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hangarGuiSfCtrl, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.releaseHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.updateChangeableComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.updateComponentsVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hangarGuiSfCtrl, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_sf_controller.hasCurrentPreset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.sfController (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController - **INHERITS** -> skeletons.gui.game_control.IHangarGuiScaleformController (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController._HangarGuiScaleformController__getChangeableComponents (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.updateChangeableComponents (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.isComponentAvailable (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.holdHangar (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.getCurrentPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.releaseHangar (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.fini (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.updateComponentsVisibility (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller.HangarGuiScaleformController.currentPresetGetter (Runtime property descriptor)