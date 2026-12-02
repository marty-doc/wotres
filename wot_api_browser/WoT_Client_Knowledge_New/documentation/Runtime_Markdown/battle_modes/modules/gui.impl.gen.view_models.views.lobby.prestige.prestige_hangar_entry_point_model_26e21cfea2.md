# gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model
- **Objects:** 11
- **Updated:** 2026-12-02 11:09:23

## Objects

### gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_hangar_entry_point_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "PrestigeBaseModel", 
    "PrestigeHangarEntryPointModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "emblem", 
    "getCurrentProgress", 
    "getEmblemType", 
    "getMaxProgress", 
    "setCurrentProgress", 
    "setMaxProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel.emblem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel.getEmblemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel.getMaxProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel.setMaxProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeHangarEntryPointModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "onShowInfo"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.prestige.prestige_base_model.PrestigeBaseModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeHangarEntryPointModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeHangarEntryPointModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel.getEmblemType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel.emblem (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel.setMaxProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel.getMaxProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeBaseModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeHangarEntryPointModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.prestige.prestige_base_model.PrestigeBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeHangarEntryPointModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.prestige.prestige_hangar_entry_point_model.PrestigeHangarEntryPointModel._initialize (Runtime class dictionary)