# dog_tags_common.components_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/dog_tags_common.components_packer
- **Objects:** 3
- **Updated:** 2026-12-02 10:58:51

## Objects

### dog_tags_common.components_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dog_tags_common/components_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_MASK_GRADE", 
    "_MASK_ID", 
    "_MASK_TEAM", 
    "absolute_import", 
    "pack_component", 
    "typing", 
    "unpack_component"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### dog_tags_common.components_packer.pack_component

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### dog_tags_common.components_packer.unpack_component

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- dog_tags_common.components_packer - **IMPORTS** -> typing (Runtime module namespace reference)