# gui.wgnc.gui_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.gui_items
- **Objects:** 103
- **Updated:** 2026-12-02 11:18:04

## Objects

### gui.wgnc.gui_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/gui_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BrowserItem", 
    "ClientLogic", 
    "ClosePollWindowFromPopUp", 
    "EVENT_BUS_SCOPE", 
    "GUIHolder", 
    "IPromoController", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "PollItem", 
    "PopUpItem", 
    "PromoLogSourceType", 
    "ReprInjector", 
    "SequenceIDGenerator", 
    "ValidationError", 
    "WGNCShowItemEvent", 
    "WGNC_GUI_INVALID_SEQS", 
    "WGNC_GUI_TYPE", 
    "WindowItem", 
    "_ButtonData", 
    "_GUIItem", 
    "_idGen", 
    "convertToLocalBG", 
    "convertToLocalIcon", 
    "dependency", 
    "g_eventBus", 
    "g_wgncEvents", 
    "namedtuple", 
    "partial"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.BrowserItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BrowserItem__closeCallbacks", 
    "_BrowserItem__handleActions", 
    "_CLOSE_CALLBACK_KEY", 
    "_handlers", 
    "getHandlers", 
    "getType", 
    "promoCtrl", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.gui_items._GUIItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.BrowserItem._BrowserItem__handleActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.BrowserItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.BrowserItem.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.BrowserItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.gui_items.BrowserItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.BrowserItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.BrowserItem.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.BrowserItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.ClientLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_seq", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.wgnc.gui_items.ClientLogic.process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actor, notID, actions, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.ClientLogic"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.wgnc.gui_items.ClosePollWindowFromPopUp

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_target", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.ClosePollWindowFromPopUp.process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actor, notID, actions, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.ClosePollWindowFromPopUp"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.wgnc.gui_items.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.gui_items.GUIHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_GUIHolder__items", 
    "all", 
    "clear", 
    "closeItem", 
    "getClientLogic", 
    "getItemByName", 
    "getItemByType", 
    "getItemsNames", 
    "hasItemType", 
    "showItem", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.GUIHolder.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.GUIHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.GUIHolder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.GUIHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.GUIHolder.closeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.GUIHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.GUIHolder.getClientLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.GUIHolder"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.wgnc.gui_items.GUIHolder.getItemByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.GUIHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.GUIHolder.getItemByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.GUIHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.GUIHolder.getItemsNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.GUIHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.GUIHolder.hasItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.GUIHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.GUIHolder.showItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.GUIHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.GUIHolder.validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.GUIHolder"
}

**Additional Topics:** User Interface, Security and Validation

### gui.wgnc.gui_items.IPromoController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.gui_items.IPromoController.getPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.gui_items.IPromoController.getUrlWithAuthParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation

### gui.wgnc.gui_items.IPromoController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.gui_items.IPromoController.isPromoOpen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.gui_items.IPromoController.isTeaserOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.gui_items.IPromoController.setNewTeaserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.gui_items.IPromoController.setUnreadPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.gui_items.IPromoController.showFieldPost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.gui_items.IPromoController.showLastTeaserPromo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.gui_items.IPromoController.showPromo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.gui_items.IPromoController.subscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.wgnc.gui_items.IPromoController.unsubscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.wgnc.gui_items.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.gui_items.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.gui_items.PollItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "close", 
    "getClientLogic", 
    "getType", 
    "show", 
    "validate"
  ], 
  "bases": [
    "gui.wgnc.gui_items.WindowItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PollItem.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PollItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PollItem.getClientLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PollItem"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.wgnc.gui_items.PollItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PollItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PollItem.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PollItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PollItem.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionsHolder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PollItem"
}

**Additional Topics:** User Interface, Security and Validation

### gui.wgnc.gui_items.PopUpItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_bg", 
    "_group", 
    "_icon", 
    "_isNotify", 
    "_priority", 
    "getBG", 
    "getGroup", 
    "getIcon", 
    "getLocalBG", 
    "getLocalIcon", 
    "getPriority", 
    "getType", 
    "hideButtons", 
    "isNotify"
  ], 
  "bases": [
    "gui.wgnc.gui_items._GUIItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PopUpItem.getBG

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PopUpItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PopUpItem.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PopUpItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PopUpItem.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PopUpItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PopUpItem.getLocalBG

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PopUpItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PopUpItem.getLocalIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PopUpItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PopUpItem.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PopUpItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PopUpItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PopUpItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PopUpItem.hideButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PopUpItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.PopUpItem.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.PopUpItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.gui_items.PromoLogSourceType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTER_BATTLE", 
    "FIRST_LOGIN", 
    "PRMP", 
    "SSE", 
    "WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.ReprInjector"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.ReprInjector"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.SequenceIDGenerator"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items.SequenceIDGenerator"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.SequenceIDGenerator"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.SequenceIDGenerator"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items.SequenceIDGenerator"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.ValidationError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** User Interface, Security and Validation

### gui.wgnc.gui_items.WGNCShowItemEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLOSE_POLL_WINDOW", 
    "SHOW_BASIC_WINDOW", 
    "SHOW_POLL_WINDOW", 
    "getNotID", 
    "getTarget"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.gui_items.WGNCShowItemEvent.getNotID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.WGNCShowItemEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.gui_items.WGNCShowItemEvent.getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.WGNCShowItemEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.gui_items.WGNC_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BASIC_WINDOW", 
    "BROWSER", 
    "COMPLEX_WINDOW", 
    "POP_UP", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.WindowItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_modal", 
    "getType", 
    "isModal", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.gui_items._GUIItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.WindowItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.WindowItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.WindowItem.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.WindowItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.WindowItem.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items.WindowItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._ButtonData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ButtonData(label, action, visible, focused)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "action", 
    "focused", 
    "label", 
    "visible"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._ButtonData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._ButtonData"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._ButtonData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ButtonData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._ButtonData"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._ButtonData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ButtonData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._ButtonData"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._ButtonData.action

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items._ButtonData"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._ButtonData.focused

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items._ButtonData"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._ButtonData.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items._ButtonData"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._ButtonData.visible

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items._ButtonData"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_body", 
    "_buttons", 
    "_hidden", 
    "_name", 
    "_note", 
    "_topic", 
    "close", 
    "getBody", 
    "getButtons", 
    "getButtonsMap", 
    "getCancelButton", 
    "getClientLogic", 
    "getName", 
    "getNote", 
    "getSubmitButton", 
    "getTopic", 
    "getType", 
    "hideButtons", 
    "isHidden", 
    "setHidden", 
    "setNote", 
    "show", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.getBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.getButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.getButtonsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.getCancelButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.getClientLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.wgnc.gui_items._GUIItem.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.getNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.getSubmitButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.getTopic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.hideButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.setHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.setNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, note)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items._GUIItem.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionsHolder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.gui_items._GUIItem"
}

**Additional Topics:** User Interface, Security and Validation

### gui.wgnc.gui_items._idGen

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.convertToLocalBG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (icon)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.convertToLocalIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (icon)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgnc.gui_items.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

## Relationships

- gui.wgnc.gui_items.PromoLogSourceType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgnc.gui_items.GUIHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.GUIHolder - **DECLARES_METHOD** -> gui.wgnc.gui_items.GUIHolder.closeItem (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder - **DECLARES_METHOD** -> gui.wgnc.gui_items.GUIHolder.all (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder - **DECLARES_METHOD** -> gui.wgnc.gui_items.GUIHolder.getItemByType (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder - **DECLARES_METHOD** -> gui.wgnc.gui_items.GUIHolder.clear (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder - **DECLARES_METHOD** -> gui.wgnc.gui_items.GUIHolder.getClientLogic (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder - **DECLARES_METHOD** -> gui.wgnc.gui_items.GUIHolder.showItem (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder - **DECLARES_METHOD** -> gui.wgnc.gui_items.GUIHolder.getItemByName (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder - **DECLARES_METHOD** -> gui.wgnc.gui_items.GUIHolder.validate (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder - **DECLARES_METHOD** -> gui.wgnc.gui_items.GUIHolder.getItemsNames (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder - **DECLARES_METHOD** -> gui.wgnc.gui_items.GUIHolder.hasItemType (Runtime class dictionary)
- gui.wgnc.gui_items.WindowItem - **INHERITS** -> gui.wgnc.gui_items._GUIItem (Runtime class __bases__)
- gui.wgnc.gui_items.WindowItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.WindowItem.show (Runtime class dictionary)
- gui.wgnc.gui_items.WindowItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.WindowItem.getType (Runtime class dictionary)
- gui.wgnc.gui_items.WindowItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.WindowItem.isModal (Runtime class dictionary)
- gui.wgnc.gui_items.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.ReprInjector - **DECLARES_METHOD** -> gui.wgnc.gui_items.ReprInjector.simple (Runtime class dictionary)
- gui.wgnc.gui_items.ReprInjector - **DECLARES_METHOD** -> gui.wgnc.gui_items.ReprInjector.withParent (Runtime class dictionary)
- gui.wgnc.gui_items - **EXPOSES_RUNTIME_INSTANCE** -> ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- gui.wgnc.gui_items.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.wgnc.gui_items.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.wgnc.gui_items.SequenceIDGenerator - **DECLARES_METHOD** -> gui.wgnc.gui_items.SequenceIDGenerator.max (Runtime class dictionary)
- gui.wgnc.gui_items.SequenceIDGenerator - **DECLARES_METHOD** -> gui.wgnc.gui_items.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.wgnc.gui_items.SequenceIDGenerator - **DECLARES_METHOD** -> gui.wgnc.gui_items.SequenceIDGenerator.next (Runtime class dictionary)
- gui.wgnc.gui_items.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.wgnc.gui_items.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.wgnc.gui_items.ClientLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.ClientLogic - **DECLARES_METHOD** -> gui.wgnc.gui_items.ClientLogic.process (Runtime class dictionary)
- gui.wgnc.gui_items.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items._GUIItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.getButtons (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.getType (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.getCancelButton (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.show (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.getClientLogic (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.getNote (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.getButtonsMap (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.setNote (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.setHidden (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.getTopic (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.close (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.validate (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.hideButtons (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.getName (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.getSubmitButton (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.isHidden (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem - **DECLARES_METHOD** -> gui.wgnc.gui_items._GUIItem.getBody (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.gui_items.IPromoController - **DECLARES_METHOD** -> gui.wgnc.gui_items.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController - **DECLARES_METHOD** -> gui.wgnc.gui_items.IPromoController.showPromo (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController - **DECLARES_METHOD** -> gui.wgnc.gui_items.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController - **DECLARES_PROPERTY** -> gui.wgnc.gui_items.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.wgnc.gui_items.IPromoController - **DECLARES_METHOD** -> gui.wgnc.gui_items.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController - **DECLARES_METHOD** -> gui.wgnc.gui_items.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController - **DECLARES_METHOD** -> gui.wgnc.gui_items.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController - **DECLARES_METHOD** -> gui.wgnc.gui_items.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController - **DECLARES_METHOD** -> gui.wgnc.gui_items.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController - **DECLARES_METHOD** -> gui.wgnc.gui_items.IPromoController.isActive (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController - **DECLARES_METHOD** -> gui.wgnc.gui_items.IPromoController.getPromoCount (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController - **DECLARES_METHOD** -> gui.wgnc.gui_items.IPromoController.showFieldPost (Runtime class dictionary)
- gui.wgnc.gui_items.ClosePollWindowFromPopUp - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.ClosePollWindowFromPopUp - **DECLARES_METHOD** -> gui.wgnc.gui_items.ClosePollWindowFromPopUp.process (Runtime class dictionary)
- gui.wgnc.gui_items.ValidationError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.gui_items.BrowserItem - **INHERITS** -> gui.wgnc.gui_items._GUIItem (Runtime class __bases__)
- gui.wgnc.gui_items.BrowserItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.BrowserItem.show (Runtime class dictionary)
- gui.wgnc.gui_items.BrowserItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.BrowserItem.getHandlers (Runtime class dictionary)
- gui.wgnc.gui_items.BrowserItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.BrowserItem.getType (Runtime class dictionary)
- gui.wgnc.gui_items.BrowserItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.BrowserItem._BrowserItem__handleActions (Runtime class dictionary)
- gui.wgnc.gui_items._ButtonData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.wgnc.gui_items._ButtonData - **DECLARES_METHOD** -> gui.wgnc.gui_items._ButtonData._make (Runtime class dictionary)
- gui.wgnc.gui_items._ButtonData - **DECLARES_PROPERTY** -> gui.wgnc.gui_items._ButtonData.visible (Runtime property descriptor)
- gui.wgnc.gui_items._ButtonData - **DECLARES_METHOD** -> gui.wgnc.gui_items._ButtonData._asdict (Runtime class dictionary)
- gui.wgnc.gui_items._ButtonData - **DECLARES_METHOD** -> gui.wgnc.gui_items._ButtonData._replace (Runtime class dictionary)
- gui.wgnc.gui_items._ButtonData - **DECLARES_PROPERTY** -> gui.wgnc.gui_items._ButtonData.label (Runtime property descriptor)
- gui.wgnc.gui_items._ButtonData - **DECLARES_PROPERTY** -> gui.wgnc.gui_items._ButtonData.action (Runtime property descriptor)
- gui.wgnc.gui_items._ButtonData - **DECLARES_PROPERTY** -> gui.wgnc.gui_items._ButtonData.focused (Runtime property descriptor)
- gui.wgnc.gui_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.wgnc.gui_items.PollItem - **INHERITS** -> gui.wgnc.gui_items.WindowItem (Runtime class __bases__)
- gui.wgnc.gui_items.PollItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PollItem.getClientLogic (Runtime class dictionary)
- gui.wgnc.gui_items.PollItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PollItem.show (Runtime class dictionary)
- gui.wgnc.gui_items.PollItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PollItem.close (Runtime class dictionary)
- gui.wgnc.gui_items.PollItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PollItem.validate (Runtime class dictionary)
- gui.wgnc.gui_items.PollItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PollItem.getType (Runtime class dictionary)
- gui.wgnc.gui_items.WGNCShowItemEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.wgnc.gui_items.WGNCShowItemEvent - **DECLARES_METHOD** -> gui.wgnc.gui_items.WGNCShowItemEvent.getNotID (Runtime class dictionary)
- gui.wgnc.gui_items.WGNCShowItemEvent - **DECLARES_METHOD** -> gui.wgnc.gui_items.WGNCShowItemEvent.getTarget (Runtime class dictionary)
- gui.wgnc.gui_items.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.PopUpItem - **INHERITS** -> gui.wgnc.gui_items._GUIItem (Runtime class __bases__)
- gui.wgnc.gui_items.PopUpItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PopUpItem.getLocalBG (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PopUpItem.getPriority (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PopUpItem.getBG (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PopUpItem.getType (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PopUpItem.getIcon (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PopUpItem.isNotify (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PopUpItem.hideButtons (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PopUpItem.getGroup (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem - **DECLARES_METHOD** -> gui.wgnc.gui_items.PopUpItem.getLocalIcon (Runtime class dictionary)
- gui.wgnc.gui_items.WGNC_GUI_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)