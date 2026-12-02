# gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget
- **Objects:** 17
- **Updated:** 2026-12-02 11:01:26

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousel_event_entry_widget.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CarouselEventEntryHolder", 
    "CarouselEventEntryMeta", 
    "IPrbListener", 
    "R", 
    "_VIEWS", 
    "_getActiveCarouselEventEntryID", 
    "absolute_import", 
    "collectCarouselEventEntryPoints", 
    "g_prbLoader", 
    "isAnyEntryVisible", 
    "itertools", 
    "typing", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_makeInjectView", 
    "_onPopulate", 
    "updateState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CarouselEventEntryMeta.CarouselEventEntryMeta", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder._onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder.updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "updateState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta.updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.R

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

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget._getActiveCarouselEventEntryID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.collectCarouselEventEntryPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.isAnyEntryVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder - **INHERITS** -> gui.Scaleform.daapi.view.meta.CarouselEventEntryMeta.CarouselEventEntryMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder.updateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta.updateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget - **IMPORTS** -> typing (Runtime module namespace reference)