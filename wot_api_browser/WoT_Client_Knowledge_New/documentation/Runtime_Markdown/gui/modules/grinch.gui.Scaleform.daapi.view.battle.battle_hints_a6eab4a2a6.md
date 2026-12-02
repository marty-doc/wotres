# grinch.gui.Scaleform.daapi.view.battle.battle_hints

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.battle.battle_hints
- **Objects:** 58
- **Updated:** 2026-12-02 11:00:14

## Objects

### grinch.gui.Scaleform.daapi.view.battle.battle_hints

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_hints.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleHint", 
    "BattleHintComponent", 
    "BattleHintsQueue", 
    "GrinchBattleHint", 
    "GrinchBattleHintComponent", 
    "GrinchBattleHintsQueue", 
    "GrinchHudComponent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "time", 
    "typing"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_component", 
    "_enqueueTime", 
    "_getLastDisplayTime", 
    "_history", 
    "_isOnCooldown", 
    "_maxPriorityOffset", 
    "_model", 
    "_params", 
    "_playSound", 
    "_startDisplayTime", 
    "canBeShown", 
    "cancelFadeOut", 
    "enqueued", 
    "getPriority", 
    "hide", 
    "isOutdated", 
    "minDisplayTimeLeft", 
    "minShowTime", 
    "model", 
    "params", 
    "setMaxPriority", 
    "show", 
    "showTime", 
    "unique", 
    "uniqueName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint._getLastDisplayTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint._isOnCooldown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint._playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.canBeShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.cancelFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.enqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.isOutdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.minDisplayTimeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.minShowTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.params

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.setMaxPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.showTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.unique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleHintComponent__sessionProvider", 
    "_cancelFadeOut", 
    "_hideHint", 
    "_showHint", 
    "cancelFadeOut", 
    "getBattleHintsQueueParams", 
    "hideHint", 
    "onFadeOutFinished", 
    "showHint"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.IBattleHintView"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent._cancelFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent._hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent._showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.cancelFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.getBattleHintsQueueParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.onFadeOutFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.showHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_delayerId", 
    "_displayed", 
    "_enabled", 
    "_fadeOutCallbackId", 
    "_hide", 
    "_logger", 
    "_maxSize", 
    "_onWaitingFadeOutTimeout", 
    "_queue", 
    "_restartDelayer", 
    "_selectNextHint", 
    "_show", 
    "_showNextHint", 
    "_startWaitingFadeOut", 
    "_stopDelayer", 
    "_stopWaitingFadeOut", 
    "_waitingForFadeOut", 
    "_withFadeOut", 
    "add", 
    "destroy", 
    "hide", 
    "ifEnabled", 
    "onFadeOutFinished", 
    "remove"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._onWaitingFadeOutTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._restartDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._selectNextHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._showNextHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._startWaitingFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._stopDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._stopWaitingFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._waitingForFadeOut

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.ifEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.onFadeOutFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getPriority", 
    "show"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.queues.BattleHint"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_hideHint", 
    "_showHint", 
    "getAlias"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
    "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent._hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent._showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent.getAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintsQueue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintsQueue.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchHudComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "GRINCH_HUD_R", 
    "gui", 
    "hud"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchHudComponent.hud

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchHudComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.battle_hints - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent - **INHERITS** -> gui.battle_control.controllers.battle_hints.component.BattleHintComponent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent - **INHERITS** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent.getAlias (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent._hideHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent._showHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.uniqueName (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.isOutdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.getPriority (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint._getLastDisplayTime (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.minDisplayTimeLeft (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.canBeShown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.minShowTime (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint._playSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.unique (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint._isOnCooldown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.hide (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.showTime (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.show (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.enqueued (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.setMaxPriority (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.params (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.model (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.cancelFadeOut (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._startWaitingFadeOut (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._onWaitingFadeOutTimeout (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.add (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.onFadeOutFinished (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._selectNextHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._stopWaitingFadeOut (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._stopDelayer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.hide (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._show (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._showNextHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.remove (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._restartDelayer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._hide (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.destroy (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._waitingForFadeOut (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.ifEnabled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint - **INHERITS** -> gui.battle_control.controllers.battle_hints.queues.BattleHint (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint.getPriority (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint.show (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent - **INHERITS** -> gui.battle_control.controllers.battle_hints.component.IBattleHintView (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent._showHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent._hideHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.hideHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.showHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent._cancelFadeOut (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.onFadeOutFinished (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.getBattleHintsQueueParams (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.cancelFadeOut (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints - **IMPORTS** -> time (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintsQueue - **INHERITS** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintsQueue - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintsQueue.destroy (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchHudComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchHudComponent - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchHudComponent.hud (Runtime property descriptor)