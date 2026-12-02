# dossiers2.common.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.common.utils
- **Objects:** 10
- **Updated:** 2026-12-02 10:58:53

## Objects

### dossiers2.common.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/common/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "absolute_import", 
    "convertDossierToText", 
    "dossiers2", 
    "getDossierVersion", 
    "printAccountDossier", 
    "printClubDossier", 
    "printDossier", 
    "printDossierFromDescr", 
    "printRated7x7Dossier", 
    "printTankmanDossier", 
    "printVehicleDossier", 
    "print_function", 
    "struct"
  ]
}

### dossiers2.common.utils.convertDossierToText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (format, dossier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### dossiers2.common.utils.getDossierVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierCompDescr, versionFormat, latestVersion)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.utils.printAccountDossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accountDossierDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.utils.printClubDossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clubDossierDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.utils.printDossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossier, format)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.utils.printDossierFromDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr, dossierGetter, format)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.utils.printRated7x7Dossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rated7x7DossierDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.utils.printTankmanDossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmanDossierDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.common.utils.printVehicleDossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDossierDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- dossiers2.common.utils - **IMPORTS** -> dossiers2 (Runtime module namespace reference)
- dossiers2.common.utils - **IMPORTS** -> struct (Runtime module namespace reference)