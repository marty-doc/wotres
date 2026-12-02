# dossiers2.custom.comp7_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.custom.comp7_helpers
- **Objects:** 24
- **Updated:** 2026-12-02 10:58:54

## Objects

### dossiers2.custom.comp7_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/custom/comp7_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "CUT_SEASON_KEY", 
    "MAX_SEASON_KEY", 
    "SEASON_KEY", 
    "absolute_import", 
    "addRecords", 
    "addSeasonRecord", 
    "archiveCutSeasons", 
    "archiveMaxSeasons", 
    "archiveSeasons", 
    "clearCutSeasonsRecords", 
    "clearSeasonsRecords", 
    "collections", 
    "getCutSeasonsRecords", 
    "getDictBlockRecordValues", 
    "getMaxSeasonsValues", 
    "getSeasonsRecords", 
    "getStaticSizeBlockRecordValues", 
    "getSumSeasonsValues", 
    "operator", 
    "prepareArchiveCutSeasonsRecords", 
    "prepareArchiveSeasonsRecords", 
    "reduce", 
    "removeRecords", 
    "updateDictRecords", 
    "updateStaticSizeBlockRecords", 
    "viewitems"
  ]
}

### dossiers2.custom.comp7_helpers.CUT_SEASON_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7CutSeason

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.comp7_helpers.MAX_SEASON_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

maxComp7Season

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.comp7_helpers.SEASON_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7Season

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.comp7_helpers.addRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordFormats, defaults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.addSeasonRecord

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, seasonKey, fields, values)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.archiveCutSeasons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (archiveName, seasonsNumber, ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.comp7_helpers.archiveMaxSeasons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (archiveName, seasonsNumber, ctx, maxSeasonsPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.comp7_helpers.archiveSeasons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (archiveName, seasonsNumber, ctx, seasonsPacking, seasonsNewPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.comp7_helpers.clearCutSeasonsRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonsNumber, ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.clearSeasonsRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonsNumber, seasonsKey, ctx, packing)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.getCutSeasonsRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonKey, seasonsNumber, ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.getDictBlockRecordValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, keyFormat, valueFormat)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.getMaxSeasonsValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonsValues)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.getSeasonsRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonKey, seasonsNumber, ctx, packing)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.getStaticSizeBlockRecordValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordsPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.getSumSeasonsValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonsValues)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.prepareArchiveCutSeasonsRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cutSeasonsValues)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.comp7_helpers.prepareArchiveSeasonsRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (values, packing)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.comp7_helpers.reduce

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.removeRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordsPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.updateDictRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, keyFormat, valueFormat, values)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.updateStaticSizeBlockRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, records)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.comp7_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- dossiers2.custom.comp7_helpers - **IMPORTS** -> operator (Runtime module namespace reference)
- dossiers2.custom.comp7_helpers - **IMPORTS** -> collections (Runtime module namespace reference)