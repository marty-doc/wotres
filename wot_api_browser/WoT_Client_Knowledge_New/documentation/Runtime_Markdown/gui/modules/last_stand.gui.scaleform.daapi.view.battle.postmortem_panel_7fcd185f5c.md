# last_stand.gui.scaleform.daapi.view.battle.postmortem_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.postmortem_panel
- **Objects:** 45
- **Updated:** 2026-12-02 11:21:23

## Objects

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/postmortem_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CallbackDelayer", 
    "LSArenaPhasesComponent", 
    "LSPostmortemPanel", 
    "PostmortemPanelMeta", 
    "R", 
    "_ATTACK_REASON_MSG_TO_EVENT", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "getVehicleRole"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent._onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent._setupEnvironment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.cleanBCMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.hideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.isLastPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.onCleanBCMarkersRequested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.onHideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_activeEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_activePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "RESPAWN_INFO", 
    "RESPAWN_TITLE", 
    "TICK_RATE", 
    "_LSPostmortemPanel__canRespawn", 
    "_LSPostmortemPanel__hasAliveTeammate", 
    "_callbacks", 
    "_dispose", 
    "_isLastPhase", 
    "_isRespawnEnabledOnServer", 
    "_makeKillerVO", 
    "_prepareMessage", 
    "_setDeadReasonInfo", 
    "_showOwnDeathInfo", 
    "_showPlayerInfo", 
    "_updateDeathInfo"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._LSPostmortemPanel__canRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._LSPostmortemPanel__hasAliveTeammate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._isLastPhase

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._isRespawnEnabledOnServer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._makeKillerVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._prepareMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._setDeadReasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO, reason, showVehicle, vehLvl, vehImg, vehClass, vehName, killerUserVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._showOwnDeathInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._showPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._updateDeathInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setCanExitS", 
    "as_setHintDescrS", 
    "as_setHintTitleS", 
    "as_showRespawnIconS", 
    "as_showSpectatorPanelS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_setCanExitS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_setHintDescrS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_setHintTitleS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_showRespawnIconS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_showSpectatorPanelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.R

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

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.getVehicleRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel - **INHERITS** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._showOwnDeathInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._updateDeathInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._isRespawnEnabledOnServer (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._LSPostmortemPanel__hasAliveTeammate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._isLastPhase (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._showPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._prepareMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._setDeadReasonInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._LSPostmortemPanel__canRespawn (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._makeKillerVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.onCleanBCMarkersRequested (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.onHideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_setHintDescrS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_showRespawnIconS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_showSpectatorPanelS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_setCanExitS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_setHintTitleS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)