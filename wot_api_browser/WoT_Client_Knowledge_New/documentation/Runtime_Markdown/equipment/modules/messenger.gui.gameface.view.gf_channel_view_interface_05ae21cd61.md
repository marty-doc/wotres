# messenger.gui.gameface.view.gf_channel_view_interface

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.gui.gameface.view.gf_channel_view_interface
- **Objects:** 4
- **Updated:** 2026-12-02 11:21:53

## Objects

### messenger.gui.gameface.view.gf_channel_view_interface

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/gameface/view/gf_channel_view_interface.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "GFChannelViewInterface"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "addMessageToView", 
    "onChannelControllerInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface.addMessageToView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface.onChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

## Relationships

- messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface - **DECLARES_METHOD** -> messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface.onChannelControllerInited (Runtime class dictionary)
- messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface - **DECLARES_METHOD** -> messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface.addMessageToView (Runtime class dictionary)