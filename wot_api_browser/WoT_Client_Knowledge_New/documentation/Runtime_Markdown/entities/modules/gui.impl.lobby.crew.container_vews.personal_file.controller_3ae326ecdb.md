# gui.impl.lobby.crew.container_vews.personal_file.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.personal_file.controller
- **Objects:** 44
- **Updated:** 2026-12-02 11:11:18

## Objects

### gui.impl.lobby.crew.container_vews.personal_file.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/personal_file/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BasePersonalCaseController", 
    "CACHE_SYNC_REASON", 
    "Event", 
    "IGuiLoader", 
    "NO_VEHICLE_ID", 
    "PersonalFileComponentViewEvents", 
    "PersonalFileInteractionController", 
    "R", 
    "dependency", 
    "showCrewPostProgressionView", 
    "showPerksDropDialog", 
    "showQuickTraining", 
    "showSkillsTraining", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "_onChangeVehicleClick", 
    "_onRetrainClick"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.controllers.InteractionController"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._onChangeVehicleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._onRetrainClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.Event"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.crew.container_vews.personal_file.controller.NO_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileComponentViewEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_events.BasePersonalCaseComponentViewEvents"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PersonalFileInteractionController__guiLoader", 
    "_PersonalFileInteractionController__isPerksResetDialogLoading", 
    "_getEvents", 
    "_getEventsProvider", 
    "_onCacheResync", 
    "_onIncreaseClick", 
    "_onResetClick", 
    "_onSetAnimationInProgress", 
    "_onSkillClick", 
    "_onSkillsTrained", 
    "_onWidgetClick", 
    "getCrewAssistSortSelection", 
    "onChangeTankman", 
    "onStopAnimations", 
    "setCrewAssistSortSelection"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onIncreaseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onResetClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onSetAnimationInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onSkillClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onSkillsTrained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onWidgetClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.getCrewAssistSortSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.setCrewAssistSortSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.showCrewPostProgressionView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.personal_file.controller.showPerksDropDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.controller.showQuickTraining

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmanInvID=-1, vehicleInvID=-1, previousViewID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.showSkillsTraining

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmanInvID, role, callback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.controller.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **INHERITS** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.setCrewAssistSortSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onSkillsTrained (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onIncreaseClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onCacheResync (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onSkillClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.getCrewAssistSortSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onResetClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onSetAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onWidgetClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileComponentViewEvents - **INHERITS** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_events.BasePersonalCaseComponentViewEvents (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.controller.Event - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.Event.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.controller.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController - **INHERITS** -> gui.impl.lobby.container_views.base.controllers.InteractionController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._onRetrainClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._onChangeVehicleClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller - **IMPORTS** -> typing (Runtime module namespace reference)