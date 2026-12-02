# skeletons.helpers.statistics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/skeletons.helpers.statistics
- **Objects:** 14
- **Updated:** 2026-12-02 11:22:49

## Objects

### skeletons.helpers.statistics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/helpers/statistics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IStatisticsCollector"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables

### skeletons.helpers.statistics.IStatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables

### skeletons.helpers.statistics.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Animation, Equipment and Consumables

### skeletons.helpers.statistics.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Animation, Equipment and Consumables

### skeletons.helpers.statistics.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Animation, Equipment and Consumables

### skeletons.helpers.statistics.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Animation, Equipment and Consumables

### skeletons.helpers.statistics.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Animation, Equipment and Consumables

### skeletons.helpers.statistics.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### skeletons.helpers.statistics.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Animation, Equipment and Consumables, Hangar and Garage

### skeletons.helpers.statistics.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables

### skeletons.helpers.statistics.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Animation, Equipment and Consumables

### skeletons.helpers.statistics.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Animation, Equipment and Consumables

### skeletons.helpers.statistics.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Animation, Equipment and Consumables

### skeletons.helpers.statistics.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Animation, Equipment and Consumables

## Relationships

- skeletons.helpers.statistics.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> skeletons.helpers.statistics.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> skeletons.helpers.statistics.IStatisticsCollector.reset (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> skeletons.helpers.statistics.IStatisticsCollector.getStatistics (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> skeletons.helpers.statistics.IStatisticsCollector.stop (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector - **DECLARES_PROPERTY** -> skeletons.helpers.statistics.IStatisticsCollector.update (Runtime property descriptor)
- skeletons.helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> skeletons.helpers.statistics.IStatisticsCollector.getSessionData (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> skeletons.helpers.statistics.IStatisticsCollector.fini (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> skeletons.helpers.statistics.IStatisticsCollector.start (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> skeletons.helpers.statistics.IStatisticsCollector.init (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> skeletons.helpers.statistics.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> skeletons.helpers.statistics.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> skeletons.helpers.statistics.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)