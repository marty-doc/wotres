# holiday_ops.helpers.navigation

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.helpers.navigation
- **Objects:** 17
- **Updated:** 2026-12-02 11:19:46

## Objects

### holiday_ops.helpers.navigation

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/navigation.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Event", 
    "HolidayOpsNavigation", 
    "_NavigationState", 
    "absolute_import"
  ]
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.closeMainViewInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.helpers.navigation.HolidayOpsNavigation.getCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.getCurrentObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.getNavigationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.onVSEObjectChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.setCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.setObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation._NavigationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentMenuName", 
    "getCurrentObject", 
    "isCloseMainViewInProcess", 
    "setCloseMainViewInProcess", 
    "setCurrentMenuName", 
    "setCurrentObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.navigation._NavigationState.getCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation._NavigationState"
}

### holiday_ops.helpers.navigation._NavigationState.getCurrentObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation._NavigationState"
}

### holiday_ops.helpers.navigation._NavigationState.isCloseMainViewInProcess

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.navigation._NavigationState"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.helpers.navigation._NavigationState.setCloseMainViewInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation._NavigationState"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.helpers.navigation._NavigationState.setCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentMenuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation._NavigationState"
}

### holiday_ops.helpers.navigation._NavigationState.setCurrentObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.navigation._NavigationState"
}

## Relationships

- holiday_ops.helpers.navigation.HolidayOpsNavigation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.navigation.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.navigation.HolidayOpsNavigation.onVSEObjectChanged (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.navigation.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.navigation.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.navigation.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.navigation.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.navigation.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.navigation.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.navigation.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.helpers.navigation._NavigationState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.navigation._NavigationState - **DECLARES_METHOD** -> holiday_ops.helpers.navigation._NavigationState.setCloseMainViewInProcess (Runtime class dictionary)
- holiday_ops.helpers.navigation._NavigationState - **DECLARES_METHOD** -> holiday_ops.helpers.navigation._NavigationState.getCurrentObject (Runtime class dictionary)
- holiday_ops.helpers.navigation._NavigationState - **DECLARES_PROPERTY** -> holiday_ops.helpers.navigation._NavigationState.isCloseMainViewInProcess (Runtime property descriptor)
- holiday_ops.helpers.navigation._NavigationState - **DECLARES_METHOD** -> holiday_ops.helpers.navigation._NavigationState.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.helpers.navigation._NavigationState - **DECLARES_METHOD** -> holiday_ops.helpers.navigation._NavigationState.setCurrentObject (Runtime class dictionary)
- holiday_ops.helpers.navigation._NavigationState - **DECLARES_METHOD** -> holiday_ops.helpers.navigation._NavigationState.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.helpers.navigation - **IMPORTS** -> Event (Runtime module namespace reference)