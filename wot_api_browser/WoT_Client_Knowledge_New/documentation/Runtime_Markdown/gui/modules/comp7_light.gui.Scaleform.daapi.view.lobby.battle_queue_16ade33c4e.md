# comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue
- **Objects:** 17
- **Updated:** 2026-12-02 10:58:35

## Objects

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/battle_queue.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7LightQueueProvider", 
    "R", 
    "RandomQueueProvider", 
    "absolute_import", 
    "backport"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "additionalInfo", 
    "getIconPath", 
    "getLayoutStr", 
    "getTankIcon", 
    "getTankInfoLabel", 
    "getTankName", 
    "needAdditionalInfo", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.RandomQueueProvider"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.additionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconlabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getLayoutStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getTankIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getTankInfoLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getTankName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.needAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.processQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.R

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

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_createCommonPlayerString", 
    "_isStartButtonDisplayed", 
    "additionalInfo", 
    "needAdditionalInfo", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._createCommonPlayerString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._isStartButtonDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vClasses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.additionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.needAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.processQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

## Relationships

- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.RandomQueueProvider (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getIconPath (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.processQueueInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.additionalInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getTankInfoLabel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getLayoutStr (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.needAdditionalInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getTankIcon (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getTankName (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.needAdditionalInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.processQueueInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._createCommonPlayerString (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.additionalInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._isStartButtonDisplayed (Runtime class dictionary)