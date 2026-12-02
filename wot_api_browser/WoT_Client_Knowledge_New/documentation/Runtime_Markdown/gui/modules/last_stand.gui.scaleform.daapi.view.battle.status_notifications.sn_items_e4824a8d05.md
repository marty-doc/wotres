# last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items
- **Objects:** 58
- **Updated:** 2026-12-02 11:21:25

## Objects

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "CallbackDelayer", 
    "HalfOverturnedSN", 
    "LSHalfOverturnedSN", 
    "LSPersonalDeathZoneSN", 
    "LSStaticDeathZoneSN", 
    "R", 
    "ShieldBuffSN", 
    "StaticDeathZoneSN", 
    "TimerSN", 
    "VEHICLE_VIEW_STATE", 
    "_BaseBuffSN", 
    "_DestroyTimerSN", 
    "_LSLocalizationProvider", 
    "_LSTYPES", 
    "absolute_import", 
    "backport", 
    "sn_items", 
    "typing"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer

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

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getSupportedLevel", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN._getSupportedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDescription"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN._getDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LSPersonalDeathZoneSN__hideTimer", 
    "_getDescription", 
    "_update", 
    "destroy", 
    "getItemID", 
    "getViewTypeID"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN._LSPersonalDeathZoneSN__hideTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSStaticDeathZoneSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSStaticDeathZoneSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSStaticDeathZoneSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.R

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

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BUFF_KEY", 
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getDescription", 
    "_getSupportedLevel", 
    "_update", 
    "getItemID", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN._getSupportedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TimerSN__applySnapshot", 
    "_TimerSN__destroyHandler", 
    "_updateTimeParams", 
    "destroy", 
    "getVO", 
    "setTimeHandler"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN._TimerSN__applySnapshot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN._TimerSN__destroyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN._updateTimeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime, finishTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN.setTimeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clazz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.VEHICLE_VIEW_STATE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BUFF_KEY", 
    "_canActivate", 
    "_hideTimer", 
    "_onBuffUpdate", 
    "_showWithTimer", 
    "_update", 
    "_updateLogic", 
    "destroy", 
    "getItemID", 
    "lsBattleGuiCtrl", 
    "start"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._canActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._hideTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._onBuffUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActvie, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._showWithTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._updateLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ANY_SUPPORTED_LEVEL", 
    "_getSupportedLevel", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN._getSupportedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_stringResource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider._stringResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSTYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "LS_DEATH_ZONE", 
    "LS_PERSONAL_DEATH_ZONE", 
    "LS_SHIELD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider._stringResource (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSTYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN.getItemID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN._getDescription (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN._update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN.getViewTypeID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN._LSPersonalDeathZoneSN__hideTimer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN._getSupportedLevel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN.getViewTypeID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN.getItemID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN.getViewTypeID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN._getSupportedLevel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN._update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN._getDescription (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN._TimerSN__destroyHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN.getVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN.setTimeHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN._TimerSN__applySnapshot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN._updateTimeParams (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN._getTitle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN.getViewTypeID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSStaticDeathZoneSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSStaticDeathZoneSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSStaticDeathZoneSN.getViewTypeID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN._getSupportedLevel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.VEHICLE_VIEW_STATE - **INHERITS** -> gui.battle_control.battle_constants.VEHICLE_VIEW_STATE (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.VEHICLE_VIEW_STATE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.getItemID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._canActivate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._onBuffUpdate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._updateLogic (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._showWithTimer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._hideTimer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN._getDescription (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items - **IMPORTS** -> BigWorld (Runtime module namespace reference)