# gui.Scaleform.daapi.view.battle.shared.game_messages_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.game_messages_panel
- **Objects:** 27
- **Updated:** 2026-12-02 11:00:46

## Objects

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleReplay", 
    "GAME_MESSAGES_CONSTS", 
    "GameMessagesPanel", 
    "GameMessagesPanelMeta", 
    "PlayerMessageData", 
    "R", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "makeRegularFinishResultLabel", 
    "namedtuple", 
    "toUpper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GAME_MESSAGES_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BASE_CAPTURED", 
    "BASE_CAPTURED_POSITIVE", 
    "BASE_CONTESTED", 
    "BASE_CONTESTED_POSITIVE", 
    "CAPTURE_BASE", 
    "DEFAULT_MESSAGE_LENGTH", 
    "DEFEAT", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "DESTROY_OBJECTIVE", 
    "DRAW", 
    "GAME_MESSAGE_PRIORITY_DEFAULT", 
    "GAME_MESSAGE_PRIORITY_END_GAME", 
    "GAME_MESSAGE_PRIORITY_HIGH", 
    "GAME_MESSAGE_PRIORITY_LOW", 
    "GENERAL_RANK_REACHED", 
    "HQ_BATTLE_STARTED", 
    "HQ_BATTLE_STARTED_POSITIVE", 
    "OBJECTIVE_DESTROYED", 
    "OBJECTIVE_DESTROYED_POSITIVE", 
    "OBJECTIVE_UNDER_ATTACK", 
    "OBJECTIVE_UNDER_ATTACK_POSITIVE", 
    "OVERTIME", 
    "RANK_UP", 
    "RETREAT", 
    "RETREAT_SUCCESSFUL", 
    "TIME_REMAINING", 
    "TIME_REMAINING_POSITIVE", 
    "UNLOCK_TANK_LEVEL", 
    "WIN", 
    "WITH_ADD_TIME", 
    "WITH_EVENT", 
    "WITH_HIDE", 
    "WITH_UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_addMessage", 
    "_dispose", 
    "_getMessageType", 
    "_populate", 
    "_sendEndGameMessage", 
    "onMessageEnded", 
    "onMessageHiding", 
    "onMessagePhaseStarted", 
    "onMessageStarted", 
    "sendEndGameMessage", 
    "setFlashObject"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.GameMessagesPanelMeta.GameMessagesPanelMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._getMessageType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winningTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._sendEndGameMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageType, subTitle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessageEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType, msgID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessageHiding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType, msgID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessagePhaseStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type, modificator, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessageStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType, modificator, msgID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.sendEndGameMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winningTeam, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.setFlashObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_addMessageS", 
    "as_clearMessagesS", 
    "onMessageEnded", 
    "onMessageHiding", 
    "onMessagePhaseStarted", 
    "onMessageStarted"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.as_addMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.as_clearMessagesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessageEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessageHiding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessagePhaseStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type, modificator, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessageStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type, modificator, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.PlayerMessageData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDict"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.playerMessageData"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.PlayerMessageData.getDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.PlayerMessageData"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.R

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

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.makeRegularFinishResultLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (finishReason, teamResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.toUpper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GAME_MESSAGES_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.PlayerMessageData - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.playerMessageData (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.PlayerMessageData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.PlayerMessageData.getDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.as_clearMessagesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.as_addMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessageHiding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessagePhaseStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessageEnded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessageStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.GameMessagesPanelMeta.GameMessagesPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._addMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessageHiding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.sendEndGameMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessageEnded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._sendEndGameMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessageStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._getMessageType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessagePhaseStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.setFlashObject (Runtime class dictionary)