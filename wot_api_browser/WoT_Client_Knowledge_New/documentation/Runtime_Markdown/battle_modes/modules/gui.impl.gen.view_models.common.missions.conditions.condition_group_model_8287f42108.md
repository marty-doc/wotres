# gui.impl.gen.view_models.common.missions.conditions.condition_group_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.common.missions.conditions.condition_group_model
- **Objects:** 9
- **Updated:** 2026-12-02 11:06:20

## Objects

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/common/missions/conditions/condition_group_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ConditionBaseModel", 
    "ConditionGroupModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getConditionType", 
    "setConditionType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel.getConditionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel.setConditionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "setItems"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel.setItems (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel.getItems (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel.getConditionType (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel.setConditionType (Runtime class dictionary)