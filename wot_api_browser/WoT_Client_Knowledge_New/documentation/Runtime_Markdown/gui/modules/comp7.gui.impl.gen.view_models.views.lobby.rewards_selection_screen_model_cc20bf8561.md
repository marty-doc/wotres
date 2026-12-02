# comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model
- **Objects:** 7
- **Updated:** 2026-12-02 10:58:10

## Objects

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_selection_screen_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "RewardsSelectionScreenModel", 
    "SelectableRewardBaseModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.RewardsSelectionScreenModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.selectable_reward_base_model.SelectableRewardBaseModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.RewardsSelectionScreenModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.RewardsSelectionScreenModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getSelectableRewardModelType", 
    "selectableRewardModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel.getSelectableRewardModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel.selectableRewardModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel"
}

## Relationships

- comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.RewardsSelectionScreenModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.selectable_reward_base_model.SelectableRewardBaseModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.RewardsSelectionScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.RewardsSelectionScreenModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel - **DECLARES_PROPERTY** -> comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel.selectableRewardModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel.getSelectableRewardModelType (Runtime class dictionary)