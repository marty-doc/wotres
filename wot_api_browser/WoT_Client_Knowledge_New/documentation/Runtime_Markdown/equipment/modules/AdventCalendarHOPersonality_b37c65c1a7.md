# AdventCalendarHOPersonality

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/AdventCalendarHOPersonality
- **Objects:** 22
- **Updated:** 2026-12-02 10:56:35

## Objects

### AdventCalendarHOPersonality

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/AdventCalendarHOPersonality.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CalendarWindow", 
    "PurchaseDialogView", 
    "RewardWindow", 
    "absolute_import", 
    "fini", 
    "init", 
    "isHolidayOpsActive", 
    "preInit", 
    "registerAdventCalendarHOQuestRewardFormatter", 
    "registerAdventNotifications", 
    "registerCalendarWindow", 
    "registerPurchaseDialogView", 
    "registerRewardWindow", 
    "start"
  ]
}

### AdventCalendarHOPersonality.CalendarWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

**Additional Topics:** User Interface

### AdventCalendarHOPersonality.PurchaseDialogView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_BALANCE_PANEL_RESOURCE", 
    "_PurchaseDialogView__hoController", 
    "_PurchaseDialogView__onOpenBoxes", 
    "_PurchaseDialogView__onSwitchResource", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getChildComponents", 
    "_getEvents", 
    "_updatePrice", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### AdventCalendarHOPersonality.PurchaseDialogView._PurchaseDialogView__onOpenBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

**Additional Topics:** User Interface, Store and Purchases

### AdventCalendarHOPersonality.PurchaseDialogView._PurchaseDialogView__onSwitchResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases

### AdventCalendarHOPersonality.PurchaseDialogView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Store and Purchases

### AdventCalendarHOPersonality.PurchaseDialogView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

**Additional Topics:** User Interface

### AdventCalendarHOPersonality.PurchaseDialogView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

**Additional Topics:** User Interface, Events and Handlers, Store and Purchases

### AdventCalendarHOPersonality.PurchaseDialogView._updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

**Additional Topics:** User Interface, Store and Purchases

### AdventCalendarHOPersonality.PurchaseDialogView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

**Additional Topics:** User Interface, Store and Purchases

### AdventCalendarHOPersonality.PurchaseDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Store and Purchases

### AdventCalendarHOPersonality.RewardWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### AdventCalendarHOPersonality.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AdventCalendarHOPersonality.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AdventCalendarHOPersonality.isHolidayOpsActive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AdventCalendarHOPersonality.preInit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AdventCalendarHOPersonality.registerAdventCalendarHOQuestRewardFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Progression and Economy

### AdventCalendarHOPersonality.registerAdventNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### AdventCalendarHOPersonality.registerCalendarWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, windowCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### AdventCalendarHOPersonality.registerPurchaseDialogView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, viewCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### AdventCalendarHOPersonality.registerRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, viewType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### AdventCalendarHOPersonality.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- AdventCalendarHOPersonality.CalendarWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- AdventCalendarHOPersonality.RewardWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- AdventCalendarHOPersonality.PurchaseDialogView - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView (Runtime class __bases__)
- AdventCalendarHOPersonality.PurchaseDialogView - **DECLARES_METHOD** -> AdventCalendarHOPersonality.PurchaseDialogView._PurchaseDialogView__onSwitchResource (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView - **DECLARES_METHOD** -> AdventCalendarHOPersonality.PurchaseDialogView._PurchaseDialogView__onOpenBoxes (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView - **DECLARES_METHOD** -> AdventCalendarHOPersonality.PurchaseDialogView._getChildComponents (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView - **DECLARES_PROPERTY** -> AdventCalendarHOPersonality.PurchaseDialogView.viewModel (Runtime property descriptor)
- AdventCalendarHOPersonality.PurchaseDialogView - **DECLARES_METHOD** -> AdventCalendarHOPersonality.PurchaseDialogView.createToolTipContent (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView - **DECLARES_METHOD** -> AdventCalendarHOPersonality.PurchaseDialogView._fillModel (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView - **DECLARES_METHOD** -> AdventCalendarHOPersonality.PurchaseDialogView._getEvents (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView - **DECLARES_METHOD** -> AdventCalendarHOPersonality.PurchaseDialogView._updatePrice (Runtime class dictionary)