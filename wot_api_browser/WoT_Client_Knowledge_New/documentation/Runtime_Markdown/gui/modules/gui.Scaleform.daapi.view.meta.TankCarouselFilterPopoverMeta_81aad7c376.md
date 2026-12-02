# gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta
- **Objects:** 9
- **Updated:** 2026-12-02 11:03:14

## Objects

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/TankCarouselFilterPopoverMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "SmartPopOverView", 
    "TankCarouselFilterPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.SmartPopOverView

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

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setInitDataS", 
    "as_setStateS", 
    "as_showCounterS", 
    "changeFilter", 
    "changeSearchNameVehicle", 
    "switchCarouselType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.as_setStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.as_showCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, countText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.changeSearchNameVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inputText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.switchCarouselType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.switchCarouselType (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.as_setStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.as_showCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)