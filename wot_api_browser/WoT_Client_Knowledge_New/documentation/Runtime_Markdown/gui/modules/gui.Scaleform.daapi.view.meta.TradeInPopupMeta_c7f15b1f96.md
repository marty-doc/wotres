# gui.Scaleform.daapi.view.meta.TradeInPopupMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.TradeInPopupMeta
- **Objects:** 6
- **Updated:** 2026-12-02 11:03:14

## Objects

### gui.Scaleform.daapi.view.meta.TradeInPopupMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/TradeInPopupMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "SmartPopOverView", 
    "TradeInPopupMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TradeInPopupMeta.SmartPopOverView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_getDPS", 
    "as_setInitDataS", 
    "onSelectVehicle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta.as_getDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta"
}

### gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta"
}

### gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta.onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta.onSelectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TradeInPopupMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)