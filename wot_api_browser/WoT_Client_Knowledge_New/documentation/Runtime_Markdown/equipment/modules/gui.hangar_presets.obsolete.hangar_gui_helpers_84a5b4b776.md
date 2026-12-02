# gui.hangar_presets.obsolete.hangar_gui_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.hangar_presets.obsolete.hangar_gui_helpers
- **Objects:** 13
- **Updated:** 2026-12-02 11:05:57

## Objects

### gui.hangar_presets.obsolete.hangar_gui_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_presets/obsolete/hangar_gui_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IHangarGuiController", 
    "dependency", 
    "hasCurrentPreset", 
    "ifComponentAvailable", 
    "ifComponentInPreset", 
    "operator", 
    "wraps"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController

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

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_helpers.hasCurrentPreset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_helpers.ifComponentAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (componentType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_helpers.ifComponentInPreset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (componentType=, defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_gui_helpers.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.sfController (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.hangar_presets.obsolete.hangar_gui_helpers - **IMPORTS** -> operator (Runtime module namespace reference)