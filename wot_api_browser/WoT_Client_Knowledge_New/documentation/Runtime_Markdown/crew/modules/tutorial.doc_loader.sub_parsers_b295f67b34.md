# tutorial.doc_loader.sub_parsers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/tutorial.doc_loader.sub_parsers
- **Objects:** 121
- **Updated:** 2026-12-02 11:23:08

## Objects

### tutorial.doc_loader.sub_parsers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/doc_loader/sub_parsers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 130, 
  "attribute_names": [
    "ACTION_TAGS", 
    "CUSTOM_VARS_PARERS", 
    "ConditionTags", 
    "GuiEventType", 
    "LAYER_NAMES", 
    "LOG_ERROR", 
    "SOUND_EVENT", 
    "_AVAILABLE_DIRECTIONS", 
    "_ArrowProps", 
    "_BASE_CONDITION_TAGS", 
    "_BASE_EFFECT_TAGS", 
    "_BASE_ENTITY_PARSERS", 
    "_COND_STATE", 
    "_CheckedComponentState", 
    "_DIALOG_SUB_PARERS", 
    "_EFFECT_TAGS", 
    "_EFFECT_TYPE", 
    "_ENTITY_PARSERS", 
    "_GAME_ITEM_CONDITION_SET", 
    "_GAME_ITEM_CONDITION_TAGS", 
    "_Padding", 
    "_TRIGGER_SUB_PARSERS", 
    "_WINDOW_SUB_PARERS", 
    "_conditions", 
    "_getClass", 
    "_parseConditions", 
    "_parseDialog", 
    "_parseEffect", 
    "_parseEffectTriggeredCondition", 
    "_parseGuiItem", 
    "_parseMessage", 
    "_parseNeededState", 
    "_parseOneState", 
    "_parseWindow", 
    "_readAction", 
    "_readActivateEffectSection", 
    "_readAsBoosterSection", 
    "_readAsDictSection", 
    "_readAsEquipmentSection", 
    "_readAsIntSequence", 
    "_readAsItemSection", 
    "_readAsItemsDict", 
    "_readAsListSection", 
    "_readAsStringSection", 
    "_readAsVehItemNameSection", 
    "_readAsVehTypeNameSection", 
    "_readClassCondition", 
    "_readClickAction", 
    "_readClickOutsideAction", 
    "_readCloseHintSection", 
    "_readCloseViewEffectSection", 
    "_readComplexCondition", 
    "_readComplexConditionAnd", 
    "_readComplexConditionOr", 
    "_readComponentOnSceneCondition", 
    "_readConnectedItemCondition", 
    "_readCurrentSceneCondition", 
    "_readDeactivateEffectSection", 
    "_readDisableAction", 
    "_readEffectNotTriggeredCondition", 
    "_readEffectTriggeredCondition", 
    "_readEffectsGroupSection", 
    "_readEnableAction", 
    "_readEscapeAction", 
    "_readFlagCondition", 
    "_readGameAttribute", 
    "_readGameItemCondition", 
    "_readGlobalActivateEffectSection", 
    "_readGlobalDeactivateEffectSection", 
    "_readGlobalFlagCondition", 
    "_readGoSceneSection", 
    "_readGuiItemCriteria", 
    "_readGuiItemPropertiesEffectSection", 
    "_readGuiItemViewCriteria", 
    "_readInvokeGuiCmdSection", 
    "_readPlayAnimationEffectSection", 
    "_readPlaySoundEffectSection", 
    "_readRemoveActionSection", 
    "_readRunTriggerEffectSection", 
    "_readSelectVehicleInHangarSection", 
    "_readServiceCondition", 
    "_readSetActionSection", 
    "_readSetAllowedToFightEffectSection", 
    "_readSetGuiItemCriteria", 
    "_readSetVarSection", 
    "_readShowDialogSection", 
    "_readShowHintSection", 
    "_readShowWindowSection", 
    "_readVarCondition", 
    "_readViewPresentCondition", 
    "_readWindowOnSceneCondition", 
    "_setReadGuiItemViewCriteria", 
    "_xml", 
    "absolute_import", 
    "effects", 
    "importlib", 
    "makeSimpleEffectReader", 
    "namedtuple", 
    "nations", 
    "parseAction", 
    "parseActions", 
    "parseBonus", 
    "parseEntity", 
    "parseHint", 
    "parseID", 
    "parseTrigger", 
    "parseVarSet", 
    "partial", 
    "readConditions", 
    "readValidateVarTriggerSection", 
    "readValues", 
    "readVarValue", 
    "resource_helper", 
    "setConditionsParsers", 
    "setDialogsParsers", 
    "setEffectsParsers", 
    "setEntitiesParsers", 
    "setTriggersParsers", 
    "setWindowsParsers", 
    "translation", 
    "tut_conditions", 
    "tutorial_chapter", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.ConditionTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.GuiEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CLICK", 
    "CLICK_OUTSIDE", 
    "DISABLE", 
    "ENABLE", 
    "ENABLED_CHANGE", 
    "ESC", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.doc_loader.sub_parsers.LAYER_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CURSOR", 
    "DIALOGS", 
    "FOCUS_ORDER", 
    "FULLSCREEN_WINDOWS", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "LAYER_ORDER", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUBVIEW", 
    "SYSTEM_MESSAGES", 
    "TOOL_TIPS", 
    "TOP_SUB_VIEW", 
    "UNDEFINED", 
    "VIEWS", 
    "WAITING", 
    "WINDOWS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.SOUND_EVENT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ANIMATION_STARTED", 
    "HINT_SHOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### tutorial.doc_loader.sub_parsers._ArrowProps

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ArrowProps(direction, loop, positionValue, textPadding)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "direction", 
    "loop", 
    "positionValue", 
    "textPadding"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### tutorial.doc_loader.sub_parsers._ArrowProps._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._ArrowProps._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ArrowProps object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._ArrowProps._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ArrowProps object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._ArrowProps.direction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._ArrowProps.loop

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._ArrowProps.positionValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._ArrowProps.textPadding

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._ArrowProps"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### tutorial.doc_loader.sub_parsers._COND_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "CREW_HAS_ANY_SKILL", 
    "EQUALS", 
    "GAME_ITEM_RELATE_STATE", 
    "GAME_ITEM_SIMPLE_STATE", 
    "HAS_OPTIONAL_DEVICES", 
    "HAS_REGULAR_CONSUMABLES", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LEVEL", 
    "MAY_INSTALL", 
    "MONEY_ENOUGH", 
    "PREMIUM", 
    "RANGE", 
    "SELECTED", 
    "UNDEFINED", 
    "UNLOCKED", 
    "XP_ENOUGH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._CheckedComponentState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CheckedComponentState(state, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "state", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers._CheckedComponentState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.sub_parsers._CheckedComponentState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers._CheckedComponentState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CheckedComponentState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.sub_parsers._CheckedComponentState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers._CheckedComponentState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CheckedComponentState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.sub_parsers._CheckedComponentState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers._CheckedComponentState.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._CheckedComponentState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers._CheckedComponentState.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._CheckedComponentState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers._EFFECT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ACTIVATE", 
    "CLEAR_SCENE", 
    "CLOSE_HINT", 
    "CLOSE_VIEW", 
    "DEACTIVATE", 
    "EFFECTS_GROUP", 
    "FINISH_TRAINING", 
    "GLOBAL_ACTIVATE", 
    "GLOBAL_DEACTIVATE", 
    "GO_SCENE", 
    "INVOKE_GUI_CMD", 
    "LOAD_VIEW", 
    "PLAY_ANIMATION", 
    "PLAY_SOUND", 
    "REFUSE_TRAINING", 
    "REMOVE_ACTION", 
    "RUN_TRIGGER", 
    "SELECT_VEHICLE_IN_HANGAR", 
    "SET_ACTION", 
    "SET_ALLOWED_TO_FIGHT", 
    "SET_GUI_ITEM_CRITERIA", 
    "SET_GUI_ITEM_VIEW_CRITERIA", 
    "SET_ITEM_PROPS", 
    "SET_VAR", 
    "SHOW_DIALOG", 
    "SHOW_HINT", 
    "SHOW_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.sub_parsers._Padding

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_Padding(left, top, right, bottom)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bottom", 
    "left", 
    "right", 
    "top"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._Padding._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._Padding._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _Padding object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._Padding._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _Padding object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._Padding.bottom

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._Padding.left

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._Padding.right

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._Padding.top

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.doc_loader.sub_parsers._Padding"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._conditions

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "tags", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "tutorial.doc_loader.sub_parsers.ConditionTags"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._getClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entityID, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._parseConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._parseDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers._parseEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.sub_parsers._parseEffectTriggeredCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.sub_parsers._parseGuiItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags, itemFlags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._parseMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._parseNeededState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._parseOneState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xml, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._parseWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers._readAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, eventType, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readActivateEffectSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readAsBoosterSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readAsDictSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readAsEquipmentSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readAsIntSequence

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readAsItemSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readAsItemsDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readAsListSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readAsStringSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readAsVehItemNameSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemName, itemIDsMethod, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readAsVehTypeNameSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readClassCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readClickAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readClickOutsideAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readCloseHintSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readCloseViewEffectSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Resources and Configuration

### tutorial.doc_loader.sub_parsers._readComplexCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readComplexConditionAnd

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readComplexConditionOr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readComponentOnSceneCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers._readConnectedItemCondition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readCurrentSceneCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readDeactivateEffectSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readDisableAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readEffectNotTriggeredCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readEffectTriggeredCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readEffectsGroupSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readEnableAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readEscapeAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readFlagCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, state, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readGameAttribute

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readGameItemCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readGlobalActivateEffectSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readGlobalDeactivateEffectSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readGlobalFlagCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readGoSceneSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readGuiItemCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readGuiItemPropertiesEffectSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readGuiItemViewCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers._readInvokeGuiCmdSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readPlayAnimationEffectSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Visual Effects, Equipment and Consumables, Resources and Configuration

### tutorial.doc_loader.sub_parsers._readPlaySoundEffectSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Visual Effects, Equipment and Consumables, Resources and Configuration

### tutorial.doc_loader.sub_parsers._readRemoveActionSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readRunTriggerEffectSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readSelectVehicleInHangarSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### tutorial.doc_loader.sub_parsers._readServiceCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readSetActionSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readSetAllowedToFightEffectSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readSetGuiItemCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readSetVarSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readShowDialogSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readShowHintSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.doc_loader.sub_parsers._readShowWindowSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### tutorial.doc_loader.sub_parsers._readVarCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers._readViewPresentCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers._readWindowOnSceneCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers._setReadGuiItemViewCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers.makeSimpleEffectReader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (effectType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.sub_parsers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.parseAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.parseActions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.parseBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.parseEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, name, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### tutorial.doc_loader.sub_parsers.parseHint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.parseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.parseTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags, chapter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.parseVarSet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.partial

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

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.readConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.readValidateVarTriggerSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, triggerID, clazz, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Security and Validation, XML and Game Configuration

### tutorial.doc_loader.sub_parsers.readValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.readVarValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.setConditionsParsers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parsers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.setDialogsParsers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parsers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.doc_loader.sub_parsers.setEffectsParsers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parsers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.sub_parsers.setEntitiesParsers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parsers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.setTriggersParsers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parsers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.sub_parsers.setWindowsParsers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parsers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### tutorial.doc_loader.sub_parsers.translation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

## Relationships

- tutorial.doc_loader.sub_parsers.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers.SOUND_EVENT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers - **IMPORTS** -> importlib (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers._CheckedComponentState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers._CheckedComponentState - **DECLARES_METHOD** -> tutorial.doc_loader.sub_parsers._CheckedComponentState._make (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._CheckedComponentState - **DECLARES_PROPERTY** -> tutorial.doc_loader.sub_parsers._CheckedComponentState.value (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._CheckedComponentState - **DECLARES_METHOD** -> tutorial.doc_loader.sub_parsers._CheckedComponentState._replace (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._CheckedComponentState - **DECLARES_PROPERTY** -> tutorial.doc_loader.sub_parsers._CheckedComponentState.state (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._CheckedComponentState - **DECLARES_METHOD** -> tutorial.doc_loader.sub_parsers._CheckedComponentState._asdict (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._Padding - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers._Padding - **DECLARES_PROPERTY** -> tutorial.doc_loader.sub_parsers._Padding.right (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._Padding - **DECLARES_METHOD** -> tutorial.doc_loader.sub_parsers._Padding._make (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._Padding - **DECLARES_METHOD** -> tutorial.doc_loader.sub_parsers._Padding._replace (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._Padding - **DECLARES_METHOD** -> tutorial.doc_loader.sub_parsers._Padding._asdict (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._Padding - **DECLARES_PROPERTY** -> tutorial.doc_loader.sub_parsers._Padding.bottom (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._Padding - **DECLARES_PROPERTY** -> tutorial.doc_loader.sub_parsers._Padding.top (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._Padding - **DECLARES_PROPERTY** -> tutorial.doc_loader.sub_parsers._Padding.left (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers - **IMPORTS** -> tutorial.data.conditions (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers - **EXPOSES_RUNTIME_INSTANCE** -> tutorial.doc_loader.sub_parsers.ConditionTags (Instance found in module global namespace)
- tutorial.doc_loader.sub_parsers - **IMPORTS** -> tutorial.data.effects (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers - **IMPORTS** -> nations (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers - **IMPORTS** -> resource_helper (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers.GuiEventType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers._ArrowProps - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers._ArrowProps - **DECLARES_METHOD** -> tutorial.doc_loader.sub_parsers._ArrowProps._make (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._ArrowProps - **DECLARES_PROPERTY** -> tutorial.doc_loader.sub_parsers._ArrowProps.direction (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._ArrowProps - **DECLARES_METHOD** -> tutorial.doc_loader.sub_parsers._ArrowProps._replace (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._ArrowProps - **DECLARES_METHOD** -> tutorial.doc_loader.sub_parsers._ArrowProps._asdict (Runtime class dictionary)
- tutorial.doc_loader.sub_parsers._ArrowProps - **DECLARES_PROPERTY** -> tutorial.doc_loader.sub_parsers._ArrowProps.textPadding (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._ArrowProps - **DECLARES_PROPERTY** -> tutorial.doc_loader.sub_parsers._ArrowProps.positionValue (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._ArrowProps - **DECLARES_PROPERTY** -> tutorial.doc_loader.sub_parsers._ArrowProps.loop (Runtime property descriptor)
- tutorial.doc_loader.sub_parsers._EFFECT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers.ConditionTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers - **IMPORTS** -> tutorial.data.chapter (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers.LAYER_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers._COND_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.sub_parsers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- tutorial.doc_loader.sub_parsers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)