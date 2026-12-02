# gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type
- **Objects:** 5
- **Updated:** 2026-12-02 11:09:34

## Objects

### gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/confirm_bottom_content_type.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BuyAndExchangeBottomContentType", 
    "ConfirmBottomContentType"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type.BuyAndExchangeBottomContentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEAL_PANEL", 
    "EXCHANGE_PANEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type.BuyAndExchangeBottomContentType._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type.BuyAndExchangeBottomContentType"
}

### gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type.ConfirmBottomContentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "SAVE_SLOTS_CONTENT", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type.ConfirmBottomContentType._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type.ConfirmBottomContentType"
}

## Relationships

- gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type.ConfirmBottomContentType - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type.ConfirmBottomContentType - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type.ConfirmBottomContentType._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type.BuyAndExchangeBottomContentType - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type.BuyAndExchangeBottomContentType - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.confirm_bottom_content_type.BuyAndExchangeBottomContentType._initialize (Runtime class dictionary)