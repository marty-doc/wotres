# gui.Scaleform.daapi.view.lobby.hangar.controls_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.controls_helpers
- **Objects:** 34
- **Updated:** 2026-12-02 11:01:29

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/controls_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DefaultHangarControlsHelper", 
    "EasyTankEquipSetupData", 
    "IEasyTankEquipController", 
    "IHangarControlsHelper", 
    "ILimitedUIController", 
    "LUI_RULES", 
    "R", 
    "RandomHangarControlsHelper", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "makeTooltip", 
    "text_styles", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.DefaultHangarControlsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getEasyTankEquipSetupData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.DefaultHangarControlsHelper.getEasyTankEquipSetupData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, needToShowRepairButton, isAvailableForVehicleByLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.DefaultHangarControlsHelper"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

EasyTankEquipSetupData(visible, enabled, tooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "enabled", 
    "tooltip", 
    "visible"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new EasyTankEquipSetupData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new EasyTankEquipSetupData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData.visible

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController.getLoadoutByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getEasyTankEquipSetupData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper.getEasyTankEquipSetupData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, needToShowRepairButton, isAvailableForVehicleByLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RES_SHORTCUT", 
    "_RandomHangarControlsHelper__easyTankEquipController", 
    "_RandomHangarControlsHelper__limitedUIController", 
    "getEasyTankEquipSetupData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper._RES_SHORTCUT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper.getEasyTankEquipSetupData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, needToShowRepairButton, isAvailableForVehicleByLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController.config (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.DefaultHangarControlsHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.DefaultHangarControlsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.DefaultHangarControlsHelper.getEasyTankEquipSetupData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper._RES_SHORTCUT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper.getEasyTankEquipSetupData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.version (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper.getEasyTankEquipSetupData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData.enabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData.tooltip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData.visible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData._asdict (Runtime class dictionary)