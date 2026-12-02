# gui.server_events.caches

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.caches
- **Objects:** 11
- **Updated:** 2026-12-02 11:16:06

## Objects

### gui.server_events.caches

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/caches.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_NavigationInfo", 
    "_g_navInfo", 
    "clearNavInfo", 
    "getNavInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.caches._NavigationInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getMarathonPrefix", 
    "getMissionsTab", 
    "getVehicleSelectorFilters", 
    "setMarathonPrefix", 
    "setMissionsTab", 
    "setVehicleSelectorFilters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.caches._NavigationInfo.getMarathonPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.caches._NavigationInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.caches._NavigationInfo.getMissionsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.caches._NavigationInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.caches._NavigationInfo.getVehicleSelectorFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.caches._NavigationInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.caches._NavigationInfo.setMarathonPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marathonPrefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.caches._NavigationInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.caches._NavigationInfo.setMissionsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.caches._NavigationInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.caches._NavigationInfo.setVehicleSelectorFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.caches._NavigationInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.caches._g_navInfo

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_marathonPrefix", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "tabID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_vehicleSelectorFilters", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_missionsTab", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.server_events.caches._NavigationInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.caches.clearNavInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.caches.getNavInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.caches - **EXPOSES_RUNTIME_INSTANCE** -> gui.server_events.caches._NavigationInfo (Instance found in module global namespace)
- gui.server_events.caches._NavigationInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.caches._NavigationInfo - **DECLARES_METHOD** -> gui.server_events.caches._NavigationInfo.setMissionsTab (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo - **DECLARES_METHOD** -> gui.server_events.caches._NavigationInfo.getMissionsTab (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo - **DECLARES_METHOD** -> gui.server_events.caches._NavigationInfo.setVehicleSelectorFilters (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo - **DECLARES_METHOD** -> gui.server_events.caches._NavigationInfo.setMarathonPrefix (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo - **DECLARES_METHOD** -> gui.server_events.caches._NavigationInfo.getMarathonPrefix (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo - **DECLARES_METHOD** -> gui.server_events.caches._NavigationInfo.getVehicleSelectorFilters (Runtime class dictionary)