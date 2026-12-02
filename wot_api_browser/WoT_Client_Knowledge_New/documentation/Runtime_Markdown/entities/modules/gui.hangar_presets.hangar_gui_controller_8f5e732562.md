# gui.hangar_presets.hangar_gui_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.hangar_presets.hangar_gui_controller
- **Objects:** 44
- **Updated:** 2026-12-02 11:05:57

## Objects

### gui.hangar_presets.hangar_gui_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_presets/hangar_gui_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "HangarGuiController", 
    "HangarGuiDynamicEconomics", 
    "HangarGuiProvidersHolder", 
    "HangarGuiScaleformController", 
    "IHangarGuiController", 
    "IPrbListener", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_HangarGuiController__getSubSystems", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "fini", 
    "init", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHangarGuiController", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiController._HangarGuiController__getSubSystems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_presets.hangar_gui_controller.HangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_HangarGuiDynamicEconomics__checkBonusCaps", 
    "_HangarGuiDynamicEconomics__checkCrystalRewards", 
    "_HangarGuiDynamicEconomics__lobbyContext", 
    "checkBonusCaps", 
    "checkCrystalRewards", 
    "checkCurrentBonusCaps", 
    "checkCurrentCrystalRewards", 
    "fini"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHangarGuiDynamicEconomics"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics._HangarGuiDynamicEconomics__checkBonusCaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, bonusCaps, guiProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics._HangarGuiDynamicEconomics__checkCrystalRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, guiProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkBonusCaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, bonusCaps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkCrystalRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkCurrentBonusCaps

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkCurrentCrystalRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EMPTY_GUI_PROVIDER", 
    "fini", 
    "getBonusGuiProvider", 
    "getCurrentGuiProvider", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHangarGuiProvidersHolder", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.getBonusGuiProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.getCurrentGuiProvider

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController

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

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController._HangarGuiScaleformController__getChangeableComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hangarGuiSfCtrl, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.currentPresetGetter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.getCurrentPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.holdHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hangar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.isComponentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hangarGuiSfCtrl, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.releaseHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.updateChangeableComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.updateComponentsVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hangarGuiSfCtrl, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController"
}

**Additional Topics:** User Interface

### gui.hangar_presets.hangar_gui_controller.IHangarGuiController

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

### gui.hangar_presets.hangar_gui_controller.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IHangarGuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_presets.hangar_gui_controller.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_presets.hangar_gui_controller.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_presets.hangar_gui_controller.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

## Relationships

- gui.hangar_presets.hangar_gui_controller.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.IHangarGuiController - **DECLARES_PROPERTY** -> gui.hangar_presets.hangar_gui_controller.IHangarGuiController.sfController (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.IHangarGuiController - **DECLARES_PROPERTY** -> gui.hangar_presets.hangar_gui_controller.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.IHangarGuiController - **DECLARES_PROPERTY** -> gui.hangar_presets.hangar_gui_controller.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController - **INHERITS** -> skeletons.gui.game_control.IHangarGuiScaleformController (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController._HangarGuiScaleformController__getChangeableComponents (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.updateChangeableComponents (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.isComponentAvailable (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.holdHangar (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.getCurrentPreset (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.releaseHangar (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.fini (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.updateComponentsVisibility (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController - **DECLARES_PROPERTY** -> gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.currentPresetGetter (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController - **INHERITS** -> skeletons.gui.game_control.IHangarGuiController (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiController._HangarGuiController__getSubSystems (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController - **DECLARES_PROPERTY** -> gui.hangar_presets.hangar_gui_controller.HangarGuiController.sfController (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiController.fini (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiController.init (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController - **DECLARES_PROPERTY** -> gui.hangar_presets.hangar_gui_controller.HangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController - **DECLARES_PROPERTY** -> gui.hangar_presets.hangar_gui_controller.HangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.IPrbListener - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.IPrbListener - **DECLARES_PROPERTY** -> gui.hangar_presets.hangar_gui_controller.IPrbListener.prbEntity (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.IPrbListener - **DECLARES_PROPERTY** -> gui.hangar_presets.hangar_gui_controller.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.IPrbListener - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder - **INHERITS** -> skeletons.gui.game_control.IHangarGuiProvidersHolder (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.fini (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.init (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.getCurrentGuiProvider (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.getBonusGuiProvider (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics - **INHERITS** -> skeletons.gui.game_control.IHangarGuiDynamicEconomics (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkBonusCaps (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkCrystalRewards (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkCurrentBonusCaps (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics._HangarGuiDynamicEconomics__checkCrystalRewards (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.fini (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkCurrentCrystalRewards (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics - **DECLARES_METHOD** -> gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics._HangarGuiDynamicEconomics__checkBonusCaps (Runtime class dictionary)