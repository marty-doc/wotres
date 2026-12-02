# gui.impl.dialogs.builders

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.dialogs.builders
- **Objects:** 119
- **Updated:** 2026-12-02 11:06:12

## Objects

### gui.impl.dialogs.builders

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/builders.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "Any", 
    "CheckBoxDialogContent", 
    "CommonBalanceContent", 
    "DialogButtons", 
    "DialogFlags", 
    "DialogPresets", 
    "Dict", 
    "ErrorDialogBuilder", 
    "FormatStringArgModel", 
    "FormattedSimpleDialogBuilder", 
    "IAppLoader", 
    "InfoDialogBuilder", 
    "Iterable", 
    "Optional", 
    "PureDialogBuilder", 
    "PureDialogWindow", 
    "R", 
    "ResPureDialogBuilder", 
    "ResSimpleDialogBuilder", 
    "SimpleDialogBuilder", 
    "SimpleDialogWindow", 
    "TYPE_CHECKING", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "WarningDialogBuilder", 
    "_DialogButton", 
    "_MessageArgs", 
    "_logger", 
    "_makeMessageArgs", 
    "_setupButtonsBasedOnRes", 
    "absolute_import", 
    "dependency", 
    "first", 
    "logging", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.CheckBoxDialogContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_CheckBoxDialogContent__onCheckBoxSelected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogContent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.CheckBoxDialogContent._CheckBoxDialogContent__onCheckBoxSelected

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.CheckBoxDialogContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.CheckBoxDialogContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.CheckBoxDialogContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.CheckBoxDialogContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.CheckBoxDialogContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.CheckBoxDialogContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.builders.CheckBoxDialogContent"
}

### gui.impl.dialogs.builders.CommonBalanceContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_CommonBalanceContent__CURRENCY_FORMATTER", 
    "_CommonBalanceContent__SPECIAL_TOOLTIPS", 
    "_CommonBalanceContent__itemsCache", 
    "_CommonBalanceContent__modelManager", 
    "_CommonBalanceContent__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.CommonBalanceContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.CommonBalanceContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.CommonBalanceContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.CommonBalanceContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.CommonBalanceContent.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.CommonBalanceContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.CommonBalanceContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.builders.CommonBalanceContent"
}

### gui.impl.dialogs.builders.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.DialogFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "TOP_FULLSCREEN_WINDOW", 
    "TOP_WINDOW", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.DialogPresets

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "BUY_BATTLE_PASS", 
    "CUSTOMIZATION_INSTALL_BOUND", 
    "DEFAULT", 
    "ERROR", 
    "INFO", 
    "MAPS_BLACKLIST", 
    "QUIT_GAME", 
    "TROPHY_DEVICE_UPGRADE", 
    "WARNING", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.DialogPresets._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.DialogPresets"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.Dict"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.ErrorDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.builders.ResSimpleDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.FormatStringArgModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ALIGN_CENTER", 
    "ALIGN_LEFT", 
    "ALIGN_RIGHT", 
    "_initialize", 
    "getAlign", 
    "getHardSpace", 
    "getName", 
    "getStyle", 
    "getValue", 
    "setAlign", 
    "setHardSpace", 
    "setName", 
    "setStyle", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.dialogs.builders.FormatStringArgModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.FormatStringArgModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.dialogs.builders.FormatStringArgModel.getAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.FormatStringArgModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.dialogs.builders.FormatStringArgModel.getHardSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.FormatStringArgModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.dialogs.builders.FormatStringArgModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.FormatStringArgModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.dialogs.builders.FormatStringArgModel.getStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.FormatStringArgModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### gui.impl.dialogs.builders.FormatStringArgModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.FormatStringArgModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.dialogs.builders.FormatStringArgModel.setAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.FormatStringArgModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.dialogs.builders.FormatStringArgModel.setHardSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.FormatStringArgModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.dialogs.builders.FormatStringArgModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.FormatStringArgModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.dialogs.builders.FormatStringArgModel.setStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.FormatStringArgModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### gui.impl.dialogs.builders.FormatStringArgModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.FormatStringArgModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.dialogs.builders.FormattedSimpleDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_DIALOG_PRESETS", 
    "setMessagesAndButtons"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.SimpleDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.FormattedSimpleDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.FormattedSimpleDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.dialogs.builders.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.builders.InfoDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.builders.ResSimpleDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.Iterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.Iterable"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_PureDialogBuilder__appLoader", 
    "_PureDialogBuilder__backImg", 
    "_PureDialogBuilder__buttons", 
    "_PureDialogBuilder__checkboxCheckedByDefault", 
    "_PureDialogBuilder__checkboxLabel", 
    "_PureDialogBuilder__flags", 
    "_PureDialogBuilder__formattedTitle", 
    "_PureDialogBuilder__icon", 
    "_PureDialogBuilder__preset", 
    "_PureDialogBuilder__showBalance", 
    "_PureDialogBuilder__title", 
    "_PureDialogBuilder__titleArgs", 
    "_windowClass", 
    "addButton", 
    "build", 
    "buildInLobby", 
    "setBackImg", 
    "setCheckboxDefaultValue", 
    "setCheckboxLabel", 
    "setFlags", 
    "setFormattedTitle", 
    "setIcon", 
    "setPreset", 
    "setShowBalance", 
    "setTitle", 
    "setTitleArgs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.addButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.buildInLobby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.setBackImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.setCheckboxDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.setCheckboxLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checkboxLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.setFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.setFormattedTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formattedTitle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.setPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.setShowBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showBalance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogBuilder.setTitleArgs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.PureDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_addArgsOfModel", 
    "_addArgsOfString", 
    "_getResultData", 
    "addButton", 
    "setBackground", 
    "setFormattedTitle", 
    "setIcon", 
    "setTitle"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogWindow"
  ]
}

### gui.impl.dialogs.builders.PureDialogWindow._addArgsOfModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arrModel, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogWindow"
}

### gui.impl.dialogs.builders.PureDialogWindow._addArgsOfString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arrModel, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogWindow"
}

### gui.impl.dialogs.builders.PureDialogWindow._getResultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogWindow"
}

### gui.impl.dialogs.builders.PureDialogWindow.addButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogWindow"
}

### gui.impl.dialogs.builders.PureDialogWindow.setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backImg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogWindow"
}

### gui.impl.dialogs.builders.PureDialogWindow.setFormattedTitle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogWindow"
}

### gui.impl.dialogs.builders.PureDialogWindow.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogWindow"
}

### gui.impl.dialogs.builders.PureDialogWindow.setTitle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.PureDialogWindow"
}

### gui.impl.dialogs.builders.R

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

### gui.impl.dialogs.builders.ResPureDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setMessagesAndButtons"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.PureDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.ResPureDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.ResPureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.ResSimpleDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setMessagesAndButtons"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.SimpleDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.ResSimpleDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.ResSimpleDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.SimpleDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SimpleDialogBuilder__formattedMessage", 
    "_SimpleDialogBuilder__message", 
    "_SimpleDialogBuilder__messageArgs", 
    "build", 
    "setFormattedMessage", 
    "setMessage", 
    "setMessageArgs"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.PureDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.SimpleDialogBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.SimpleDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.SimpleDialogBuilder.setFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formattedMessage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.SimpleDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.SimpleDialogBuilder.setMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.SimpleDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.SimpleDialogBuilder.setMessageArgs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.SimpleDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.SimpleDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "contentViewModel", 
    "setFormattedMessage", 
    "setMessage"
  ], 
  "bases": [
    "gui.impl.pub.pure_dialog_window.PureDialogWindow"
  ]
}

### gui.impl.dialogs.builders.SimpleDialogWindow.contentViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.builders.SimpleDialogWindow"
}

### gui.impl.dialogs.builders.SimpleDialogWindow.setFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.SimpleDialogWindow"
}

### gui.impl.dialogs.builders.SimpleDialogWindow.setMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders.SimpleDialogWindow"
}

### gui.impl.dialogs.builders.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.dialogs.builders.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.impl.dialogs.builders.WarningDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.builders.ResSimpleDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.dialogs.builders._DialogButton

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DialogButton(name, label, isFocused, soundDown, rawLabel)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isFocused", 
    "label", 
    "name", 
    "rawLabel", 
    "soundDown"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.dialogs.builders._DialogButton._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders._DialogButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._DialogButton._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DialogButton object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders._DialogButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._DialogButton._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DialogButton object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders._DialogButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._DialogButton.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.builders._DialogButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._DialogButton.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.builders._DialogButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._DialogButton.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.builders._DialogButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._DialogButton.rawLabel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.builders._DialogButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._DialogButton.soundDown

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.builders._DialogButton"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.dialogs.builders._MessageArgs

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_MessageArgs(args, fmtArgs, namedFmtArgs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "fmtArgs", 
    "namedFmtArgs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._MessageArgs._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders._MessageArgs"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._MessageArgs._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _MessageArgs object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders._MessageArgs"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._MessageArgs._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _MessageArgs object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.builders._MessageArgs"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._MessageArgs.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.builders._MessageArgs"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._MessageArgs.fmtArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.builders._MessageArgs"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._MessageArgs.namedFmtArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.builders._MessageArgs"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.dialogs.builders._makeMessageArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args=, fmtArgs=, namedFmtArgs=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders._setupButtonsBasedOnRes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.builders.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.dialogs.builders.SimpleDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.PureDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.builders.SimpleDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.SimpleDialogBuilder.build (Runtime class dictionary)
- gui.impl.dialogs.builders.SimpleDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.SimpleDialogBuilder.setMessage (Runtime class dictionary)
- gui.impl.dialogs.builders.SimpleDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.SimpleDialogBuilder.setMessageArgs (Runtime class dictionary)
- gui.impl.dialogs.builders.SimpleDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.SimpleDialogBuilder.setFormattedMessage (Runtime class dictionary)
- gui.impl.dialogs.builders.FormattedSimpleDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.SimpleDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.builders.FormattedSimpleDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.FormattedSimpleDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.impl.dialogs.builders.ResSimpleDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.SimpleDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.builders.ResSimpleDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.ResSimpleDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.impl.dialogs.builders - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.dialogs.builders.ErrorDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.ResSimpleDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.builders.PureDialogBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.setTitleArgs (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.setTitle (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.setCheckboxDefaultValue (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.setFormattedTitle (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.addButton (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.setCheckboxLabel (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.setFlags (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.setBackImg (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.buildInLobby (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.setIcon (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.setShowBalance (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.build (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogBuilder.setPreset (Runtime class dictionary)
- gui.impl.dialogs.builders.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.dialogs.builders.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.impl.dialogs.builders.Dict - **DECLARES_METHOD** -> gui.impl.dialogs.builders.Dict._gorg (Runtime class dictionary)
- gui.impl.dialogs.builders.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.dialogs.builders.WarningDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.ResSimpleDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.builders.PureDialogWindow - **INHERITS** -> gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.dialogs.builders.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogWindow._addArgsOfModel (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogWindow._addArgsOfString (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogWindow.setTitle (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogWindow._getResultData (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogWindow.setFormattedTitle (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogWindow.addButton (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogWindow.setBackground (Runtime class dictionary)
- gui.impl.dialogs.builders.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.builders.PureDialogWindow.setIcon (Runtime class dictionary)
- gui.impl.dialogs.builders.SimpleDialogWindow - **INHERITS** -> gui.impl.pub.pure_dialog_window.PureDialogWindow (Runtime class __bases__)
- gui.impl.dialogs.builders.SimpleDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.builders.SimpleDialogWindow.setMessage (Runtime class dictionary)
- gui.impl.dialogs.builders.SimpleDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.builders.SimpleDialogWindow.setFormattedMessage (Runtime class dictionary)
- gui.impl.dialogs.builders.SimpleDialogWindow - **DECLARES_PROPERTY** -> gui.impl.dialogs.builders.SimpleDialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.dialogs.builders - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.dialogs.builders.FormatStringArgModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.builders.FormatStringArgModel - **DECLARES_METHOD** -> gui.impl.dialogs.builders.FormatStringArgModel.setValue (Runtime class dictionary)
- gui.impl.dialogs.builders.FormatStringArgModel - **DECLARES_METHOD** -> gui.impl.dialogs.builders.FormatStringArgModel.setName (Runtime class dictionary)
- gui.impl.dialogs.builders.FormatStringArgModel - **DECLARES_METHOD** -> gui.impl.dialogs.builders.FormatStringArgModel.setAlign (Runtime class dictionary)
- gui.impl.dialogs.builders.FormatStringArgModel - **DECLARES_METHOD** -> gui.impl.dialogs.builders.FormatStringArgModel.setStyle (Runtime class dictionary)
- gui.impl.dialogs.builders.FormatStringArgModel - **DECLARES_METHOD** -> gui.impl.dialogs.builders.FormatStringArgModel.getStyle (Runtime class dictionary)
- gui.impl.dialogs.builders.FormatStringArgModel - **DECLARES_METHOD** -> gui.impl.dialogs.builders.FormatStringArgModel.getAlign (Runtime class dictionary)
- gui.impl.dialogs.builders.FormatStringArgModel - **DECLARES_METHOD** -> gui.impl.dialogs.builders.FormatStringArgModel.getName (Runtime class dictionary)
- gui.impl.dialogs.builders.FormatStringArgModel - **DECLARES_METHOD** -> gui.impl.dialogs.builders.FormatStringArgModel.getValue (Runtime class dictionary)
- gui.impl.dialogs.builders.FormatStringArgModel - **DECLARES_METHOD** -> gui.impl.dialogs.builders.FormatStringArgModel.setHardSpace (Runtime class dictionary)
- gui.impl.dialogs.builders.FormatStringArgModel - **DECLARES_METHOD** -> gui.impl.dialogs.builders.FormatStringArgModel.getHardSpace (Runtime class dictionary)
- gui.impl.dialogs.builders.FormatStringArgModel - **DECLARES_METHOD** -> gui.impl.dialogs.builders.FormatStringArgModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.builders.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.builders.DialogPresets - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.builders.DialogPresets - **DECLARES_METHOD** -> gui.impl.dialogs.builders.DialogPresets._initialize (Runtime class dictionary)
- gui.impl.dialogs.builders.InfoDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.ResSimpleDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.builders.DialogFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.builders - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.builders.CheckBoxDialogContent - **INHERITS** -> gui.impl.pub.dialog_window.DialogContent (Runtime class __bases__)
- gui.impl.dialogs.builders.CheckBoxDialogContent - **DECLARES_PROPERTY** -> gui.impl.dialogs.builders.CheckBoxDialogContent.viewModel (Runtime property descriptor)
- gui.impl.dialogs.builders.CheckBoxDialogContent - **DECLARES_METHOD** -> gui.impl.dialogs.builders.CheckBoxDialogContent._finalize (Runtime class dictionary)
- gui.impl.dialogs.builders.CheckBoxDialogContent - **DECLARES_METHOD** -> gui.impl.dialogs.builders.CheckBoxDialogContent._onLoading (Runtime class dictionary)
- gui.impl.dialogs.builders.CheckBoxDialogContent - **DECLARES_METHOD** -> gui.impl.dialogs.builders.CheckBoxDialogContent._CheckBoxDialogContent__onCheckBoxSelected (Runtime class dictionary)
- gui.impl.dialogs.builders.ResPureDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.PureDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.builders.ResPureDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.builders.ResPureDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.impl.dialogs.builders._MessageArgs - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.builders._MessageArgs - **DECLARES_METHOD** -> gui.impl.dialogs.builders._MessageArgs._make (Runtime class dictionary)
- gui.impl.dialogs.builders._MessageArgs - **DECLARES_PROPERTY** -> gui.impl.dialogs.builders._MessageArgs.args (Runtime property descriptor)
- gui.impl.dialogs.builders._MessageArgs - **DECLARES_PROPERTY** -> gui.impl.dialogs.builders._MessageArgs.fmtArgs (Runtime property descriptor)
- gui.impl.dialogs.builders._MessageArgs - **DECLARES_METHOD** -> gui.impl.dialogs.builders._MessageArgs._replace (Runtime class dictionary)
- gui.impl.dialogs.builders._MessageArgs - **DECLARES_PROPERTY** -> gui.impl.dialogs.builders._MessageArgs.namedFmtArgs (Runtime property descriptor)
- gui.impl.dialogs.builders._MessageArgs - **DECLARES_METHOD** -> gui.impl.dialogs.builders._MessageArgs._asdict (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.fini (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.init (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.dialogs.builders.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.builders.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.dialogs.builders._DialogButton - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.builders._DialogButton - **DECLARES_METHOD** -> gui.impl.dialogs.builders._DialogButton._make (Runtime class dictionary)
- gui.impl.dialogs.builders._DialogButton - **DECLARES_PROPERTY** -> gui.impl.dialogs.builders._DialogButton.soundDown (Runtime property descriptor)
- gui.impl.dialogs.builders._DialogButton - **DECLARES_METHOD** -> gui.impl.dialogs.builders._DialogButton._replace (Runtime class dictionary)
- gui.impl.dialogs.builders._DialogButton - **DECLARES_METHOD** -> gui.impl.dialogs.builders._DialogButton._asdict (Runtime class dictionary)
- gui.impl.dialogs.builders._DialogButton - **DECLARES_PROPERTY** -> gui.impl.dialogs.builders._DialogButton.name (Runtime property descriptor)
- gui.impl.dialogs.builders._DialogButton - **DECLARES_PROPERTY** -> gui.impl.dialogs.builders._DialogButton.label (Runtime property descriptor)
- gui.impl.dialogs.builders._DialogButton - **DECLARES_PROPERTY** -> gui.impl.dialogs.builders._DialogButton.isFocused (Runtime property descriptor)
- gui.impl.dialogs.builders._DialogButton - **DECLARES_PROPERTY** -> gui.impl.dialogs.builders._DialogButton.rawLabel (Runtime property descriptor)
- gui.impl.dialogs.builders.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.dialogs.builders.CommonBalanceContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.builders.CommonBalanceContent - **DECLARES_METHOD** -> gui.impl.dialogs.builders.CommonBalanceContent._finalize (Runtime class dictionary)
- gui.impl.dialogs.builders.CommonBalanceContent - **DECLARES_METHOD** -> gui.impl.dialogs.builders.CommonBalanceContent.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.builders.CommonBalanceContent - **DECLARES_METHOD** -> gui.impl.dialogs.builders.CommonBalanceContent._initialize (Runtime class dictionary)
- gui.impl.dialogs.builders.CommonBalanceContent - **DECLARES_PROPERTY** -> gui.impl.dialogs.builders.CommonBalanceContent.viewModel (Runtime property descriptor)
- gui.impl.dialogs.builders.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- gui.impl.dialogs.builders.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.builders.Iterable - **DECLARES_METHOD** -> gui.impl.dialogs.builders.Iterable._gorg (Runtime class dictionary)