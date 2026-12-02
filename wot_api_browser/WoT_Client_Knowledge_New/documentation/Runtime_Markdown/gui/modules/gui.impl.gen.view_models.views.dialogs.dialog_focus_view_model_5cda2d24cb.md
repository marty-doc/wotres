# gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model
- **Objects:** 7
- **Updated:** 2026-12-02 11:06:37

## Objects

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_focus_view_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DialogBaseFocusViewModel", 
    "DialogFocusViewModel"
  ]
}

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getFocusedIndex", 
    "setFocusedIndex"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel"
}

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel.getFocusedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel"
}

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel.setFocusedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel"
}

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogFocusViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT_FOCUSED_INDEX", 
    "NOT_FOCUSED_INDEX", 
    "_initialize", 
    "onTabPressed"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.dialog_base_focus_view_model.DialogBaseFocusViewModel"
  ]
}

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogFocusViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogFocusViewModel"
}

## Relationships

- gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel.getFocusedIndex (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel.setFocusedIndex (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogFocusViewModel - **INHERITS** -> gui.impl.gen.view_models.views.dialogs.dialog_base_focus_view_model.DialogBaseFocusViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogFocusViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogFocusViewModel._initialize (Runtime class dictionary)