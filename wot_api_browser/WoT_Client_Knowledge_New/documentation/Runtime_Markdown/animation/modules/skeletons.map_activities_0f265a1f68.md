# skeletons.map_activities

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.map_activities
- **Objects:** 6
- **Updated:** 2026-12-02 11:22:49

## Objects

### skeletons.map_activities

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/map_activities.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IMapActivities"
  ]
}

**Additional Topics:** Equipment and Consumables

### skeletons.map_activities.IMapActivities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "generateOfflineActivities", 
    "setPauseVisuals", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### skeletons.map_activities.IMapActivities.generateOfflineActivities

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.map_activities.IMapActivities"
}

**Additional Topics:** Equipment and Consumables

### skeletons.map_activities.IMapActivities.setPauseVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.map_activities.IMapActivities"
}

**Additional Topics:** Equipment and Consumables

### skeletons.map_activities.IMapActivities.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, targetTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.map_activities.IMapActivities"
}

**Additional Topics:** Equipment and Consumables

### skeletons.map_activities.IMapActivities.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.map_activities.IMapActivities"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- skeletons.map_activities.IMapActivities - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.map_activities.IMapActivities - **DECLARES_METHOD** -> skeletons.map_activities.IMapActivities.start (Runtime class dictionary)
- skeletons.map_activities.IMapActivities - **DECLARES_METHOD** -> skeletons.map_activities.IMapActivities.setPauseVisuals (Runtime class dictionary)
- skeletons.map_activities.IMapActivities - **DECLARES_METHOD** -> skeletons.map_activities.IMapActivities.generateOfflineActivities (Runtime class dictionary)
- skeletons.map_activities.IMapActivities - **DECLARES_METHOD** -> skeletons.map_activities.IMapActivities.stop (Runtime class dictionary)