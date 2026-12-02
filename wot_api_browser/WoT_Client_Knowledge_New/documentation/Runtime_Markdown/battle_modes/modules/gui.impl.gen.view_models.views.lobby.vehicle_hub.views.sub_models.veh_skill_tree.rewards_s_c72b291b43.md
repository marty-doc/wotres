# gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model
- **Objects:** 24
- **Updated:** 2026-12-02 11:10:06

## Objects

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Enum", 
    "IconBonusModel", 
    "RewardStatus", 
    "RewardsSlotModel"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.Enum"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.Enum"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACHIEVED", 
    "AVAILABLE", 
    "BLOCKED", 
    "PROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardStatus"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getHasPreview", 
    "getLevel", 
    "getRarity", 
    "getState", 
    "getSubtitle", 
    "getTitle", 
    "setHasPreview", 
    "setLevel", 
    "setRarity", 
    "setState", 
    "setSubtitle", 
    "setTitle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.getHasPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.getRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.getSubtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.setHasPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.setRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.setSubtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel.getIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.IconBonusModel.setIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.setRarity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.getSubtitle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.setLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.getRarity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.getState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.getTitle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.setHasPreview (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.setState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.setSubtitle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.getLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.getHasPreview (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardsSlotModel.setTitle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardStatus - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.RewardStatus._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.Enum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.veh_skill_tree.rewards_slot_model.Enum._convert (Runtime class dictionary)