# frameworks.wulf.py_object_wrappers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.py_object_wrappers
- **Objects:** 181
- **Updated:** 2026-12-02 10:58:58

## Objects

### frameworks.wulf.py_object_wrappers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/py_object_wrappers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "IS_WEB", 
    "PyGuiApplication", 
    "PyObjectArray", 
    "PyObjectCommand", 
    "PyObjectMap", 
    "PyObjectView", 
    "PyObjectViewModel", 
    "PyObjectViewSettings", 
    "PyObjectWindow", 
    "PyObjectWindowSettings", 
    "PyObjectWindowsArea", 
    "PyResAccessor", 
    "Resource", 
    "ValueType", 
    "_py_objects", 
    "absolute_import", 
    "caseMap", 
    "getDateFormat", 
    "getImagePath", 
    "getLayoutPath", 
    "getNumberFormat", 
    "getRealFormat", 
    "getSoundEffectId", 
    "getTimeFormat", 
    "getTranslatedKey", 
    "getTranslatedPluralText", 
    "getTranslatedPluralTextByResId", 
    "getTranslatedText", 
    "getTranslatedTextByResId", 
    "isTranslatedKeyValid", 
    "isTranslatedTextExisted"
  ]
}

### frameworks.wulf.py_object_wrappers.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### frameworks.wulf.py_object_wrappers.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### frameworks.wulf.py_object_wrappers.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "destroy", 
    "formatters", 
    "initialize", 
    "isInitialized", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "setServerTimeCallback", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: _wulf.PyGuiApplication) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

**Additional Topics:** Damage and Destruction

### frameworks.wulf.py_object_wrappers.PyGuiApplication.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.initialize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

initialize(self: _wulf.PyGuiApplication) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.isInitialized

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isInitialized(self: _wulf.PyGuiApplication) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

**Additional Topics:** Resources and Configuration

### frameworks.wulf.py_object_wrappers.PyGuiApplication.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.setServerTimeCallback

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setServerTimeCallback(self: _wulf.PyGuiApplication, arg0: Callable[[], float]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Python API and Object Model

### frameworks.wulf.py_object_wrappers.PyGuiApplication.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

**Additional Topics:** Logging and Diagnostics

### frameworks.wulf.py_object_wrappers.PyGuiApplication.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectArray

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getSize", 
    "getValue", 
    "invalidate", 
    "removeValue", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "toString"
  ], 
  "bases": [
    "_wulf.PyObjectPresentation"
  ]
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addArray

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addArray(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addBool(self: _wulf.PyObjectArray, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addMap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addMap(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addNumber

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addNumber(self: _wulf.PyObjectArray, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addReal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addReal(self: _wulf.PyObjectArray, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addResource

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addResource(self: _wulf.PyObjectArray, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

**Additional Topics:** Resources and Configuration

### frameworks.wulf.py_object_wrappers.PyObjectArray.addString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addString(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addViewModel

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addViewModel(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectArray.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

clear(self: _wulf.PyObjectArray) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.getSize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getSize(self: _wulf.PyObjectArray) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.getValue

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getValue(self: _wulf.PyObjectArray, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.invalidate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invalidate(self: _wulf.PyObjectArray) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

**Additional Topics:** Security and Validation

### frameworks.wulf.py_object_wrappers.PyObjectArray.removeValue

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeValue(self: _wulf.PyObjectArray, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.removeValues

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeValues(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.reserve

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reserve(self: _wulf.PyObjectArray, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setArray

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setArray(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setBool(self: _wulf.PyObjectArray, arg0: int, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setMap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMap(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setNumber

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setNumber(self: _wulf.PyObjectArray, arg0: int, arg1: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setReal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setReal(self: _wulf.PyObjectArray, arg0: int, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setResource

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setResource(self: _wulf.PyObjectArray, arg0: int, arg1: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

**Additional Topics:** Resources and Configuration

### frameworks.wulf.py_object_wrappers.PyObjectArray.setString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setString(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setViewModel

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setViewModel(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectArray.toString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

toString(self: _wulf.PyObjectArray) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "execute", 
    "name"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### frameworks.wulf.py_object_wrappers.PyObjectCommand.execute

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

execute(self: _wulf.PyObjectCommand, args: BW::ScriptDict = {}) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectCommand"
}

### frameworks.wulf.py_object_wrappers.PyObjectCommand.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectCommand"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "commit", 
    "create", 
    "getSize", 
    "hold", 
    "rollback", 
    "toString"
  ], 
  "bases": [
    "_wulf.PyObjectPresentation"
  ]
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

clear(self: _wulf.PyObjectMap) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.commit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

commit(self: _wulf.PyObjectMap) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.create

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

create(arg0: BW::WULF::ValueType, arg1: BW::WULF::ValueType, arg2: BW::ScriptObject) -> _wulf.PyObjectMap

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.getSize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getSize(self: _wulf.PyObjectMap) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.hold

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

hold(self: _wulf.PyObjectMap) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.rollback

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

rollback(self: _wulf.PyObjectMap) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.toString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

toString(self: _wulf.PyObjectMap) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

**Additional Topics:** Localization and Text

### frameworks.wulf.py_object_wrappers.PyObjectView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "addChild", 
    "checkViewFlags", 
    "destroy", 
    "getChild", 
    "getParent", 
    "getParentWindow", 
    "getSubView", 
    "getWindow", 
    "layoutID", 
    "load", 
    "removeChild", 
    "setSubView", 
    "sharedLayoutID", 
    "uniqueID", 
    "viewFlags", 
    "viewModel", 
    "viewStatus"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.addChild

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addChild(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.checkViewFlags

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

checkViewFlags(self: _wulf.PyObjectView, arg0: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: _wulf.PyObjectView) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** Damage and Destruction, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.getChild

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getChild(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.getParent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getParent(self: _wulf.PyObjectView) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getParentWindow(self: _wulf.PyObjectView) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.getSubView

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getSubView(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.getWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getWindow(self: _wulf.PyObjectView) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.load

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

load(self: _wulf.PyObjectView) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.removeChild

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeChild(self: _wulf.PyObjectView, arg0: int, arg1: bool) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.setSubView

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setSubView(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.viewFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectView.viewStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "addArrayField", 
    "addBoolField", 
    "addCommand", 
    "addField", 
    "addMapField", 
    "addNumberField", 
    "addRealField", 
    "addResourceField", 
    "addStringField", 
    "addViewModelField", 
    "commit", 
    "getArray", 
    "getBool", 
    "getMap", 
    "getNumber", 
    "getReal", 
    "getResource", 
    "getString", 
    "getValue", 
    "getViewModel", 
    "hold", 
    "rollback", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setValue", 
    "setViewModel", 
    "toString"
  ], 
  "bases": [
    "_wulf.PyObjectPresentation"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addArrayField

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addArrayField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addBoolField

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addBoolField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addCommand

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addCommand(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: _wulf.PyObjectCommand) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addField

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: int, arg2: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addMapField

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addMapField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addNumberField

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addNumberField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addRealField

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addRealField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addResourceField

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addResourceField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Resources and Configuration

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addStringField

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addStringField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addViewModelField

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addViewModelField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

commit(self: _wulf.PyObjectViewModel) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getArray

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getArray(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getBool(self: _wulf.PyObjectViewModel, arg0: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getMap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getMap(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getNumber

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getNumber(self: _wulf.PyObjectViewModel, arg0: int) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getReal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getReal(self: _wulf.PyObjectViewModel, arg0: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getResource

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getResource(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getString(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getValue

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getValue(self: _wulf.PyObjectViewModel, arg0: int, arg1: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getViewModel

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getViewModel(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

hold(self: _wulf.PyObjectViewModel) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

rollback(self: _wulf.PyObjectViewModel) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setArray

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setArray(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setBool(self: _wulf.PyObjectViewModel, arg0: int, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setMap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMap(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setNumber

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setNumber(self: _wulf.PyObjectViewModel, arg0: int, arg1: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setReal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setReal(self: _wulf.PyObjectViewModel, arg0: int, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setResource

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setResource(self: _wulf.PyObjectViewModel, arg0: int, arg1: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setString(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setValue

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setValue(self: _wulf.PyObjectViewModel, arg0: int, arg1: int, arg2: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setViewModel

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setViewModel(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.toString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

toString(self: _wulf.PyObjectViewModel) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "flags", 
    "layoutID", 
    "model", 
    "sharedLayoutID"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "areaID", 
    "calculateGlobalPosition", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "hide", 
    "isHidden", 
    "isModal", 
    "layer", 
    "load", 
    "parent", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "tryFocus", 
    "uniqueID", 
    "windowFlags", 
    "windowPosition", 
    "windowSize", 
    "windowStatus"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.calculateGlobalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

checkWindowFlags(self: _wulf.PyObjectWindow, arg0: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface, Python API and Object Model

### frameworks.wulf.py_object_wrappers.PyObjectWindow.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: _wulf.PyObjectWindow) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** Damage and Destruction, User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.hide

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

hide(self: _wulf.PyObjectWindow, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isHidden(self: _wulf.PyObjectWindow) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.isModal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isModal(self: _wulf.PyObjectWindow) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.load

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

load(self: _wulf.PyObjectWindow) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.reload

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reload(self: _wulf.PyObjectWindow) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.resetLayer

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

resetLayer(self: _wulf.PyObjectWindow) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.setContent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setContent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.setDecorator

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setDecorator(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface, Python API and Object Model

### frameworks.wulf.py_object_wrappers.PyObjectWindow.setLayer

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setLayer(self: _wulf.PyObjectWindow, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.setParent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setParent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectWindow) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.show

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

show(self: _wulf.PyObjectWindow, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.tryFocus

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tryFocus(self: _wulf.PyObjectWindow) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.windowPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface

### frameworks.wulf.py_object_wrappers.PyObjectWindow.windowSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectWindow.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "areaID", 
    "content", 
    "decorator", 
    "flags", 
    "layer", 
    "name", 
    "ownerViewID", 
    "parent"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Resources and Configuration

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.ownerViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "addPyWindow", 
    "areaID", 
    "cascadePyWindow", 
    "centerPyWindow", 
    "getFirstPyWindow", 
    "getLastPyWindow", 
    "getNextPyNeighbor", 
    "getPreviousPyNeighbor", 
    "movePyWindow", 
    "removePyWindow"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.addPyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addPyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.cascadePyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cascadePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.centerPyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

centerPyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getFirstPyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getFirstPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getLastPyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getLastPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getNextPyNeighbor

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getNextPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getPreviousPyNeighbor

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getPreviousPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.movePyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

movePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.removePyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removePyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.py_object_wrappers.PyResAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "dyn", 
    "exists", 
    "isValid", 
    "items", 
    "keys", 
    "length", 
    "num", 
    "values"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### frameworks.wulf.py_object_wrappers.PyResAccessor.dyn

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dyn(*args, **kwargs)
Overloaded function.

1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Return the child node named `attr` (str) or indexed `attr` (int),
without raising if it doesn't exist - check the result's validity
(bool(node)) before using it.

2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Return the child node named/indexed `attr`, or `default` (or the
'invalid' node if `default` is None) when no such child exists.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

**Additional Topics:** Localization and Text, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyResAccessor.exists

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyResAccessor.isValid

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyResAccessor.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

### frameworks.wulf.py_object_wrappers.PyResAccessor.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

**Additional Topics:** XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyResAccessor.length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

**Additional Topics:** XML and Game Configuration

### frameworks.wulf.py_object_wrappers.PyResAccessor.num

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

num(*args, **kwargs)
Overloaded function.

1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Alias for dyn(attr) - access a child whose name is a digit-prefixed
(e.g. numeric) key.

2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Alias for dyn(attr, default) - access a child whose name is a
digit-prefixed (e.g. numeric) key, with a fallback default.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

**Additional Topics:** Localization and Text

### frameworks.wulf.py_object_wrappers.PyResAccessor.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

### frameworks.wulf.py_object_wrappers.Resource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Resources and Configuration

### frameworks.wulf.py_object_wrappers.ValueType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  REAL

  MAP

  NONE

  RESOURCE

  STRING

  VIEW_MODEL

  BOOL

  ARRAY

  NUMBER

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ARRAY", 
    "BOOL", 
    "MAP", 
    "NONE", 
    "NUMBER", 
    "REAL", 
    "RESOURCE", 
    "STRING", 
    "VIEW_MODEL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Maps and Environment, Resources and Configuration

### frameworks.wulf.py_object_wrappers.ValueType.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.ValueType"
}

### frameworks.wulf.py_object_wrappers.caseMap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

caseMap(arg0: unicode, arg1: int) -> BW::ScriptString

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### frameworks.wulf.py_object_wrappers.getDateFormat

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getDateFormat(arg0: float, arg1: int) -> BW::ScriptString

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getImagePath

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getImagePath(arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### frameworks.wulf.py_object_wrappers.getLayoutPath

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getLayoutPath(arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### frameworks.wulf.py_object_wrappers.getNumberFormat

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getNumberFormat(arg0: int, arg1: int) -> BW::ScriptString

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getRealFormat

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getRealFormat(value: float, type: int, fractionLen: int = 2) -> BW::ScriptString

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getSoundEffectId

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getSoundEffectId(arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Visual Effects

### frameworks.wulf.py_object_wrappers.getTimeFormat

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getTimeFormat(arg0: float, arg1: int) -> BW::ScriptString

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getTranslatedKey

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getTranslatedKey(arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getTranslatedPluralText

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getTranslatedPluralText(key: unicode, pluralKey: unicode, n: int, args: BW::ScriptObject = None) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### frameworks.wulf.py_object_wrappers.getTranslatedPluralTextByResId

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getTranslatedPluralTextByResId(key: int, n: int, args: BW::ScriptObject = None) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### frameworks.wulf.py_object_wrappers.getTranslatedText

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getTranslatedText(key: unicode, args: BW::ScriptObject = None) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### frameworks.wulf.py_object_wrappers.getTranslatedTextByResId

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getTranslatedTextByResId(value: int, args: BW::ScriptObject = None) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### frameworks.wulf.py_object_wrappers.isTranslatedKeyValid

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

isTranslatedKeyValid(arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### frameworks.wulf.py_object_wrappers.isTranslatedTextExisted

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

isTranslatedTextExisted(arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

## Relationships

- frameworks.wulf.py_object_wrappers - **IMPORTS** -> _wulf (Runtime module namespace reference)
- frameworks.wulf.py_object_wrappers.PyGuiApplication - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyGuiApplication.scale (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyGuiApplication.resourceManager (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyGuiApplication.uiLogger (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyGuiApplication.formatters (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyGuiApplication.setServerTimeCallback (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyGuiApplication - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyGuiApplication.isInitialized (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyGuiApplication - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyGuiApplication.initialize (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyGuiApplication - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyGuiApplication.destroy (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyGuiApplication.layoutManager (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyGuiApplication.windowsManager (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyGuiApplication.tutorial (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyResAccessor - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyResAccessor - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyResAccessor.isValid (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyResAccessor.exists (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyResAccessor.keys (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyResAccessor.dyn (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyResAccessor.num (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyResAccessor.values (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyResAccessor.items (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyResAccessor.length (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView - **INHERITS** -> _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectView.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectView.layoutID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectView.viewStatus (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectView.getParent (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectView.viewFlags (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectView.getChild (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectView.viewModel (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectView.getParentWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectView.load (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectView.getSubView (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectView.removeChild (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectView.setSubView (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectView.addChild (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectView.checkViewFlags (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectView.uniqueID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectView.getWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectView.destroy (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.Resource - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **INHERITS** -> _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.load (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.tryFocus (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.parent (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.show (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.layer (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.windowSize (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.uniqueID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.setLayer (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.setContent (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.decorator (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.calculateGlobalPosition (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.areaID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.hide (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.isHidden (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.setParent (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.resetLayer (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.windowPosition (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.windowFlags (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.checkWindowFlags (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.content (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.reload (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.destroy (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.setDecorator (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.isModal (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindow.windowStatus (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectCommand - **INHERITS** -> _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectCommand - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectCommand.execute (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectCommand - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectCommand.name (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectViewSettings - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectViewSettings.layoutID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectViewSettings.flags (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectViewSettings.model (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectViewSettings.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea - **INHERITS** -> _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.centerPyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.areaID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.removePyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.cascadePyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getNextPyNeighbor (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.movePyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.addPyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getLastPyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getFirstPyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getPreviousPyNeighbor (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap - **INHERITS** -> _wulf.PyObjectPresentation (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectMap - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectMap.getSize (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectMap.toString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectMap.rollback (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectMap.commit (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectMap.create (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectMap.hold (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectMap.clear (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.ValueType - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.ValueType - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.ValueType.name (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **INHERITS** -> _wulf.PyObjectPresentation (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.invalidate (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.addMap (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.getSize (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.clear (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.addReal (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.setViewModel (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.setBool (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.addBool (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.addViewModel (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.addArray (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.setNumber (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.setReal (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.setMap (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.addNumber (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.removeValues (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.setString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.setResource (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.addResource (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.getValue (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.toString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.setArray (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.removeValue (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.addString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectArray.reserve (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **INHERITS** -> _wulf.PyObjectPresentation (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.addArrayField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.setValue (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.rollback (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.getString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.setResource (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.addResourceField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.setNumber (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.getMap (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.setString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.setReal (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.addMapField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.setBool (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.addStringField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.addBoolField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.addNumberField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.addViewModelField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.getResource (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.getViewModel (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.getArray (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.setMap (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.getNumber (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.addField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.addCommand (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.addRealField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.setViewModel (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.getValue (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.toString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.setArray (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.commit (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.getBool (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.hold (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel - **DECLARES_METHOD** -> frameworks.wulf.py_object_wrappers.PyObjectViewModel.getReal (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.content (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.areaID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.flags (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.parent (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.layer (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.name (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.ownerViewID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.decorator (Runtime property descriptor)