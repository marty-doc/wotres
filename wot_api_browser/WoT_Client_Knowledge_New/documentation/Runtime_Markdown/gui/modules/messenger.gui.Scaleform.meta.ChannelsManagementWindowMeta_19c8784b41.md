# messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta
- **Objects:** 12
- **Updated:** 2026-12-02 11:21:50

## Objects

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/meta/ChannelsManagementWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ChannelsManagementWindowMeta"
  ]
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_freezSearchButtonS", 
    "as_getDataProviderS", 
    "as_hideChannelNameInputS", 
    "createChannel", 
    "getSearchLimitLabel", 
    "joinToChannel", 
    "searchToken"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.as_freezSearchButtonS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.as_getDataProviderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.as_hideChannelNameInputS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.createChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, usePassword, password, retype)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.getSearchLimitLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.joinToChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.searchToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

## Relationships

- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.as_hideChannelNameInputS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.as_getDataProviderS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.getSearchLimitLabel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.as_freezSearchButtonS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.joinToChannel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.createChannel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.searchToken (Runtime class dictionary)