# gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta
- **Objects:** 12
- **Updated:** 2026-12-02 11:03:13

## Objects

### gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/StrongholdBattlesListViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseRallyListView", 
    "StrongholdBattlesListViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_dispose", 
    "_onUserActionReceived", 
    "_populate", 
    "_updateVehiclesLabel", 
    "getPyDataProvider", 
    "getRallyDetails", 
    "setData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView"
}

### gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView._onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView"
}

### gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView"
}

### gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView._updateVehiclesLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minVal, maxVal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView"
}

### gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView.getPyDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView"
}

### gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView.getRallyDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView"
}

### gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView"
}

### gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.StrongholdBattlesListViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onFocusChange", 
    "updateBrowser"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.BaseRallyListView.BaseRallyListView"
  ]
}

### gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.StrongholdBattlesListViewMeta.onFocusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.StrongholdBattlesListViewMeta"
}

### gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.StrongholdBattlesListViewMeta.updateBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.StrongholdBattlesListViewMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.StrongholdBattlesListViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyListView.BaseRallyListView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.StrongholdBattlesListViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.StrongholdBattlesListViewMeta.updateBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.StrongholdBattlesListViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.StrongholdBattlesListViewMeta.onFocusChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView - **INHERITS** -> gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView.getRallyDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView._updateVehiclesLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView._onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView.getPyDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.BaseRallyListView.setData (Runtime class dictionary)