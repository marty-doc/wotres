# gui.impl.lobby.tank_setup.intro_ammunition_setup_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.intro_ammunition_setup_view
- **Objects:** 32
- **Updated:** 2026-12-02 11:13:32

## Objects

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/intro_ammunition_setup_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "IGuiLoader", 
    "InfoView", 
    "R", 
    "TankSetupConstants", 
    "UI_STORAGE_KEYS", 
    "_IntroAmmunitionSetupView", 
    "_logger", 
    "createContentData", 
    "dependency", 
    "getInfoWindowProc", 
    "getIntroAmmunitionSetupWindowProc", 
    "logging", 
    "playEnterTankSetupView", 
    "playExitTankSetupView", 
    "showIntro", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_InfoView__onClose", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView._InfoView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.TankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.TankSetupConstants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.UI_STORAGE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACHIEVEMENT_EDIT_VIEW_VISITED", 
    "AUTO_RELOAD_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOOT_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN", 
    "C11N_VEHICLE_LIST_HINT_ACTION_TAKEN", 
    "DISABLE_ANIMATED_TOOLTIP", 
    "DUAL_ACCURACY_HIGHLIGHTS_COUNTER", 
    "DUAL_GUN_HIGHLIGHTS_COUNTER", 
    "FIELD_POST_HINT_IS_SHOWN", 
    "IS_CONFIRM_EMAIL_OVERLAY_ALLOWED", 
    "LIMITED_UI_ALL_NOVICE_RULES_COMPLETED", 
    "MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN", 
    "NEW_C11N_SECTION_HINT_ACTION_TAKEN", 
    "ONE_TIME_GIFT_INTRO_SHOWN", 
    "OPTIONAL_DEVICE_SETUP_INTRO_SHOWN", 
    "POST_PROGRESSION_INTRO_SHOWN", 
    "REFERRAL_BUTTON_CIRCLES_SHOWN", 
    "ROCKET_ACCELERATION_HIGHLIGHTS_COUNTER", 
    "STEAM_ADD_EMAIL_OVERLAY_SHOWN", 
    "TURBOSHAFT_HIGHLIGHTS_COUNTER", 
    "TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "VEHICLE_C11N_FILTER_HINT_ACTION_TAKEN", 
    "VEH_PREVIEW_POST_PROGRESSION_BULLET_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_IntroAmmunitionSetupView__hasTankSetupView", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_guiLoader", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.common.info_view.InfoView"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.createContentData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.getInfoWindowProc

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.getIntroAmmunitionSetupWindowProc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.playEnterTankSetupView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.playExitTankSetupView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.showIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView._InfoView__onClose (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.UI_STORAGE_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView - **INHERITS** -> gui.impl.lobby.common.info_view.InfoView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view - **IMPORTS** -> typing (Runtime module namespace reference)