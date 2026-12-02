# comp7_light.gui.impl.lobby.platoon.view.platoon_members_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.platoon.view.platoon_members_view
- **Objects:** 186
- **Updated:** 2026-12-02 10:58:44

## Objects

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/platoon/view/platoon_members_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "CLIENT_UNIT_CMD", 
    "ChatSubview", 
    "Comp7LightMembersView", 
    "Comp7LightSlotModel", 
    "Comp7LightWindowModel", 
    "DropdownItem", 
    "ErrorType", 
    "IComp7LightController", 
    "ILobbyContext", 
    "PrebattleTypes", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "SquadBonusTooltipContent", 
    "SquadMembersView", 
    "_LayoutStyle", 
    "absolute_import", 
    "args2params", 
    "backport", 
    "dependency", 
    "g_eventDispatcher", 
    "getPlatoonBonusState", 
    "prbEntityProperty", 
    "prb_getters"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.CLIENT_UNIT_CMD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SET_COMP7_LIGHT_SQUAD_SIZE", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_ChatSubview__addListeners", 
    "_ChatSubview__addMessage", 
    "_ChatSubview__anonymizerController", 
    "_ChatSubview__clearMessages", 
    "_ChatSubview__onAnonymizerStateChanged", 
    "_ChatSubview__onChannelControllerChanged", 
    "_ChatSubview__onInputCleared", 
    "_ChatSubview__onSend", 
    "_ChatSubview__platoonCtrl", 
    "_ChatSubview__removeListeners", 
    "_ChatSubview__updateHeaderText", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "addMessageToView", 
    "onChannelControllerInited", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__clearMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelController)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onInputCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.addMessageToView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.onChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_Comp7LightMembersView__comp7LightController", 
    "_Comp7LightMembersView__getDropDownItemTooltipText", 
    "_Comp7LightMembersView__getDropDownTooltipText", 
    "_Comp7LightMembersView__lobbyCtx", 
    "_Comp7LightMembersView__onMemberCountDropdown", 
    "_Comp7LightMembersView__updateDropDown", 
    "_Comp7LightMembersView__updateDropdownItem", 
    "_Comp7LightMembersView__updateEntityState", 
    "_Comp7LightMembersView__updateMemberCountDropdown", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviews", 
    "_getLayoutStyle", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_hasFreeSlot", 
    "_initWindowModeSpecificData", 
    "_layoutID", 
    "_prebattleType", 
    "_removeListeners", 
    "_setModeSlotSpecificData", 
    "_slotModelClass", 
    "_updateHeader", 
    "_viewModelClass", 
    "createToolTipContent", 
    "prbEntity"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__getDropDownItemTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__getDropDownTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__onMemberCountDropdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateDropDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateDropdownItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, playersCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateEntityState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateMemberCountDropdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._getLayoutStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._initWindowModeSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._setModeSlotSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._slotModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._updateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightSlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.platoon.slot_model.SlotModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getHeaderType", 
    "getSlots", 
    "getSlotsType", 
    "header", 
    "setSlots"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.platoon.members_window_model.MembersWindowModel"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.getHeaderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.header

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getMetaType", 
    "meta"
  ], 
  "bases": [
    "gui.impl.gen.view_models.ui_kit.gf_drop_down_item.GfDropDownItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem.getMetaType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem.meta

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ErrorType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "MODEOFFLINE", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ErrorType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ErrorType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLEROYAL", 
    "COMP7", 
    "COMP7LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUNRANDOM", 
    "MAPBOX", 
    "SQUAD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "_SquadMembersView__getActionButtonStateVO", 
    "_SquadMembersView__getClientID", 
    "_SquadMembersView__handleSetPrebattleCoolDown", 
    "_SquadMembersView__onAvailableTiersForSearchChanged", 
    "_SquadMembersView__onFocusChange", 
    "_SquadMembersView__onMinimized", 
    "_SquadMembersView__onPlayerSpeaking", 
    "_SquadMembersView__onServerSettingsChange", 
    "_SquadMembersView__onStatusChangedContextMenu", 
    "_SquadMembersView__onUserActionReceived", 
    "_SquadMembersView__onUsersReceived", 
    "_SquadMembersView__setPreBattleCarouselFocus", 
    "_SquadMembersView__setPreBattleCarouselOpened", 
    "_SquadMembersView__updateVoiceChatToggleState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviewToLayout", 
    "_addSubviews", 
    "_convertSlotLabelData", 
    "_createPremiumBonusModel", 
    "_createXpBonusModel", 
    "_eventsCache", 
    "_finalize", 
    "_getActionButtonStateInfo", 
    "_getEstimatedTimeInQueue", 
    "_getIsVehiclePremium", 
    "_getLayoutStyle", 
    "_getPlatoonSlotsData", 
    "_getTitle", 
    "_getWTRStatus", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_hasFreeSlot", 
    "_initWindowData", 
    "_initWindowModeSpecificData", 
    "_initialize", 
    "_isCommander", 
    "_itemsCache", 
    "_layoutID", 
    "_lobbyContext", 
    "_onFindPlayers", 
    "_onHidden", 
    "_onInviteFriends", 
    "_onLeavePlatoon", 
    "_onLoading", 
    "_onShown", 
    "_onSwitchReady", 
    "_onToggleMuteAll", 
    "_platoonCtrl", 
    "_prebattleType", 
    "_removeListeners", 
    "_setBonusInformation", 
    "_setHeaderBg", 
    "_setModeSlotSpecificData", 
    "_setNoBonusInformation", 
    "_setPlayerData", 
    "_setVehicleData", 
    "_slotModelClass", 
    "_updateButtons", 
    "_updateFindPlayersButton", 
    "_updateHeader", 
    "_updateMembers", 
    "_updateReadyButton", 
    "_viewModelClass", 
    "bwProto", 
    "createContextMenu", 
    "createPopOverContent", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "getPrebattleType", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, isSpeak)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFocusIn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isWindowOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviewToLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subview)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._convertSlotLabelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotLabelArray, slotLabelHtml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createPremiumBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createXpBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getActionButtonStateInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getIsVehiclePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getLayoutStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWTRStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowModeSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onFindPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onInviteFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLeavePlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onSwitchReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onToggleMuteAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setHeaderBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setModeSlotSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setNoBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setPlayerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._slotModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateFindPlayersButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateReadyButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HORIZONTAL", 
    "HORIZONTAL_SHORT", 
    "VERTICAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.getPlatoonBonusState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

## Relationships

- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.platoon.members_window_model.MembersWindowModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.getHeaderType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.getSlotsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.header (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.setSlots (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.getSlots (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightSlotModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.platoon.slot_model.SlotModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightSlotModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightSlotModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem - **INHERITS** -> gui.impl.gen.view_models.ui_kit.gf_drop_down_item.GfDropDownItem (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem.getMetaType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem.meta (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__onMemberCountDropdown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._setModeSlotSpecificData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView.prbEntity (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateMemberCountDropdown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__getDropDownTooltipText (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._initWindowModeSpecificData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._getLayoutStyle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._addSubviews (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateDropdownItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._hasFreeSlot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._updateHeader (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__getDropDownItemTooltipText (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._viewModelClass (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateEntityState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateDropDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._slotModelClass (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getCredentials (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setCredentials (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.CLIENT_UNIT_CMD - **INHERITS** -> UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.CLIENT_UNIT_CMD - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ErrorType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ErrorType - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ErrorType._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWTRStatus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onHidden (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateHeader (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onShown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateReadyButton (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setPlayerData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._viewModelClass (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._isCommander (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getTitle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onInviteFriends (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onSwitchReady (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onFindPlayers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setBonusInformation (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createPopOverContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._slotModelClass (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setVehicleData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateButtons (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateMembers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrebattleType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviews (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setHeaderBg (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **INHERITS** -> messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.addMessageToView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getRoleEquipment (Runtime class dictionary)