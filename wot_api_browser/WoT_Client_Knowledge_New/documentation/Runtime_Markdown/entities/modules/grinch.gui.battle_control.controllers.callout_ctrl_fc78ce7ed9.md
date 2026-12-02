# grinch.gui.battle_control.controllers.callout_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/grinch.gui.battle_control.controllers.callout_ctrl
- **Objects:** 29
- **Updated:** 2026-12-02 11:00:21

## Objects

### grinch.gui.battle_control.controllers.callout_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/battle_control/controllers/callout_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CalloutController", 
    "GrinchCalloutController", 
    "absolute_import", 
    "createCalloutController"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_CalloutController__activateListeners", 
    "_CalloutController__appLoader", 
    "_CalloutController__commendationsCtrl", 
    "_CalloutController__deactivateListeners", 
    "_CalloutController__delayOpenRadialMenu", 
    "_CalloutController__enabledForArenaBonusType", 
    "_CalloutController__executeHide", 
    "_CalloutController__guiLoader", 
    "_CalloutController__handleCalloutButtonEvent", 
    "_CalloutController__onBattleCommunicationChanged", 
    "_CalloutController__onCalloutHidingFinished", 
    "_CalloutController__onCommandReceived", 
    "_CalloutController__openRadialMenu", 
    "_CalloutController__openTabScreen", 
    "_CalloutController__setRadialMenuOpen", 
    "_isContainerStateOK", 
    "battleCommunications", 
    "clearViewComponents", 
    "fireCalloutDisplayEvent", 
    "getControllerID", 
    "handleCalloutAndRadialMenuKeyPress", 
    "handleTabScreenKeyPress", 
    "isCommendationCalloutActive", 
    "isRadialMenuOpened", 
    "resetRadialMenuData", 
    "sessionProvider", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__activateListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__deactivateListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__delayOpenRadialMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__enabledForArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__executeHide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__handleCalloutButtonEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__onBattleCommunicationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__onCalloutHidingFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__onCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__openRadialMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__openTabScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Equipment and Consumables

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__setRadialMenuOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._isContainerStateOK

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.fireCalloutDisplayEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.handleCalloutAndRadialMenuKeyPress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.handleTabScreenKeyPress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Equipment and Consumables

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.isCommendationCalloutActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.isRadialMenuOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.resetRadialMenuData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.GrinchCalloutController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_openRadialMenu"
  ], 
  "bases": [
    "gui.battle_control.controllers.callout_ctrl.CalloutController"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.GrinchCalloutController._openRadialMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.GrinchCalloutController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.callout_ctrl.createCalloutController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- grinch.gui.battle_control.controllers.callout_ctrl.GrinchCalloutController - **INHERITS** -> gui.battle_control.controllers.callout_ctrl.CalloutController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.callout_ctrl.GrinchCalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.GrinchCalloutController._openRadialMenu (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.fireCalloutDisplayEvent (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.isCommendationCalloutActive (Runtime property descriptor)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__executeHide (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__delayOpenRadialMenu (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.handleTabScreenKeyPress (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__onCalloutHidingFinished (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__openRadialMenu (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__deactivateListeners (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.handleCalloutAndRadialMenuKeyPress (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.resetRadialMenuData (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._isContainerStateOK (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__enabledForArenaBonusType (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__openTabScreen (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__activateListeners (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__onCommandReceived (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__onBattleCommunicationChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.setViewComponents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.startControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__setRadialMenuOpen (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.clearViewComponents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.isRadialMenuOpened (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__handleCalloutButtonEvent (Runtime class dictionary)