# gui.impl.lobby.tank_setup.main_tank_setup.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.main_tank_setup.base
- **Objects:** 29
- **Updated:** 2026-12-02 11:13:33

## Objects

### gui.impl.lobby.tank_setup.main_tank_setup.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/main_tank_setup/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AsyncReturn", 
    "BaseSubModelView", 
    "MainTankSetupView", 
    "_logger", 
    "await_callback", 
    "logging", 
    "playSectionSelectSound", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_isLoaded", 
    "_removeListeners", 
    "_viewModel", 
    "finalize", 
    "initialize", 
    "isLoaded", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic", 
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_MainTankSetupView__isLocked", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_builder", 
    "_doSwitch", 
    "_subViews", 
    "canQuit", 
    "currentVehicleUpdated", 
    "finalize", 
    "getCurrentSubView", 
    "getSelectedSetup", 
    "getSubView", 
    "initialize", 
    "onLoading", 
    "resetVehicle", 
    "setLocked", 
    "switch", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView._doSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.canQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.currentVehicleUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.getCurrentSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.getSelectedSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.getSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.resetVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.setLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.playSectionSelectSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.main_tank_setup.base.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.main_tank_setup.base - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.main_tank_setup.base.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.main_tank_setup.base - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.setLocked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.resetVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.getSubView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView._doSwitch (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.switch (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.getCurrentSubView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.currentVehicleUpdated (Runtime class dictionary)