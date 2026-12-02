# items.writers.shared_writers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.writers.shared_writers
- **Objects:** 14
- **Updated:** 2026-12-02 11:20:22

## Objects

### items.writers.shared_writers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/writers/shared_writers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ALLOWED_EMBLEM_SLOTS", 
    "ALLOWED_PROJECTION_DECALS_ANCHORS", 
    "ALLOWED_SLOTS_ANCHORS", 
    "LOG_ERROR", 
    "ResMgr", 
    "_xml", 
    "absolute_import", 
    "c11n_constants", 
    "component_constants", 
    "shared_components", 
    "typing", 
    "writeAnchorSlots", 
    "writeAttachmentSlots", 
    "writeBuilders", 
    "writeCustomizationSlots", 
    "writeEmblemSlots", 
    "writeLodDist", 
    "writeMiscSlots", 
    "writeModelsSets", 
    "writeObjectSlots", 
    "writeProjectionSlots", 
    "writeSlotPrefabs", 
    "writeSwingingSettings"
  ]
}

### items.writers.shared_writers.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.shared_writers.writeAnchorSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotDS, slot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.shared_writers.writeAttachmentSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotDS, slot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.shared_writers.writeBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (builders, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.shared_writers.writeCustomizationSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slots, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.writers.shared_writers.writeEmblemSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotDS, slot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.shared_writers.writeLodDist

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dist, section, subsectionName, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.shared_writers.writeMiscSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotDS, slot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.shared_writers.writeModelsSets

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### items.writers.shared_writers.writeObjectSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (objectSlots, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.shared_writers.writeProjectionSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotDS, slot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.shared_writers.writeSlotPrefabs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotPrefabs, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.shared_writers.writeSwingingSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

## Relationships

- items.writers.shared_writers - **IMPORTS** -> items.components.c11n_constants (Runtime module namespace reference)
- items.writers.shared_writers - **IMPORTS** -> typing (Runtime module namespace reference)
- items.writers.shared_writers - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.writers.shared_writers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.writers.shared_writers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.writers.shared_writers - **IMPORTS** -> items.components.shared_components (Runtime module namespace reference)