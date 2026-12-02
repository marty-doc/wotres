# gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model
- **Objects:** 71
- **Updated:** 2026-12-02 11:08:01

## Objects

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseCrewViewModel", 
    "BooksListComponentModel", 
    "FreeXpBookComponentModel", 
    "LearningResultsComponentModel", 
    "MentoringLicenseComponentModel", 
    "QuickTrainingViewModel", 
    "TipsListComponentModel"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBackButtonLabel", 
    "getIsButtonBarVisible", 
    "onAbout", 
    "onBack", 
    "onClose", 
    "onHangar", 
    "setBackButtonLabel", 
    "setIsButtonBarVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel.getBackButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel.getIsButtonBarVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel.setBackButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel.setIsButtonBarVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "buy", 
    "getItems", 
    "getItemsType", 
    "mouseEnter", 
    "openPostProgression", 
    "select", 
    "setItems"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.components.component_base_model.ComponentBaseModel"
  ]
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel.getItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getCurrentXpValue", 
    "getDiscountSize", 
    "getExchangeRate", 
    "getHasError", 
    "getIsDisabled", 
    "getMaxXpValue", 
    "manualInput", 
    "mouseEnter", 
    "select", 
    "setCurrentXpValue", 
    "setDiscountSize", 
    "setExchangeRate", 
    "setHasError", 
    "setIsDisabled", 
    "setMaxXpValue", 
    "update"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.components.component_base_model.ComponentBaseModel"
  ]
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.getCurrentXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.getDiscountSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.getExchangeRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.getHasError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.getMaxXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.setCurrentXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.setDiscountSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.setExchangeRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.setHasError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.setMaxXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "cancel", 
    "getCrewXpAmount", 
    "getPersonalXpAmount", 
    "learn", 
    "setCrewXpAmount", 
    "setPersonalXpAmount"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.components.component_base_model.ComponentBaseModel"
  ]
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel.getCrewXpAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel.getPersonalXpAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel.setCrewXpAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel.setPersonalXpAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getAmount", 
    "getIsEnabled", 
    "getIsVisible", 
    "openMentoring", 
    "setAmount", 
    "setIsEnabled", 
    "setIsVisible"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.components.component_base_model.ComponentBaseModel"
  ]
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel.getAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel.setAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel.setIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_initialize", 
    "books", 
    "freeXp", 
    "getBooksType", 
    "getFreeXpType", 
    "getIsAnyTankmanHasPerkLimit", 
    "getIsCurrentTankmanHasLowEfficiency", 
    "getIsCurrentTankmanHasPerkLimit", 
    "getIsWholeCrewHasPerkLimit", 
    "getLearningResultsType", 
    "getMentoringLicenseType", 
    "getNationName", 
    "getTankmanName", 
    "getTipsType", 
    "getVehicleName", 
    "goToProfile", 
    "learningResults", 
    "mentoringLicense", 
    "mouseLeave", 
    "setIsAnyTankmanHasPerkLimit", 
    "setIsCurrentTankmanHasLowEfficiency", 
    "setIsCurrentTankmanHasPerkLimit", 
    "setIsWholeCrewHasPerkLimit", 
    "setNationName", 
    "setTankmanName", 
    "setVehicleName", 
    "tips"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.books

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.freeXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getBooksType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getFreeXpType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getIsAnyTankmanHasPerkLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** Crew and Skills, User Interface, Equipment and Consumables, Vehicles

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getIsCurrentTankmanHasLowEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getIsCurrentTankmanHasPerkLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** Crew and Skills, User Interface, Equipment and Consumables, Vehicles

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getIsWholeCrewHasPerkLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** Crew and Skills, User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getLearningResultsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getMentoringLicenseType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getNationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getTankmanName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getTipsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.learningResults

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.mentoringLicense

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setIsAnyTankmanHasPerkLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** Crew and Skills, User Interface, Equipment and Consumables, Vehicles

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setIsCurrentTankmanHasLowEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setIsCurrentTankmanHasPerkLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** Crew and Skills, User Interface, Equipment and Consumables, Vehicles

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setIsWholeCrewHasPerkLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** Crew and Skills, User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setNationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setTankmanName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.tips

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "setItems"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.components.component_base_model.ComponentBaseModel"
  ]
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel.getItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel"
}

**Additional Topics:** User Interface

### gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel"
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.components.component_base_model.ComponentBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.setDiscountSize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.getCurrentXpValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.getMaxXpValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.getDiscountSize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.setIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.setMaxXpValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.getHasError (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.getExchangeRate (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.getIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.setCurrentXpValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.setHasError (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel.setExchangeRate (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.FreeXpBookComponentModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.components.component_base_model.ComponentBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel.getItemsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel.getItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel.setItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BooksListComponentModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.components.component_base_model.ComponentBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel.getPersonalXpAmount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel.setPersonalXpAmount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel.setCrewXpAmount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.LearningResultsComponentModel.getCrewXpAmount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.components.component_base_model.ComponentBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel.getAmount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel.getIsEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel.setIsVisible (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel.setIsEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel.setAmount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.MentoringLicenseComponentModel.getIsVisible (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel.setBackButtonLabel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel.setIsButtonBarVisible (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel.getIsButtonBarVisible (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.BaseCrewViewModel.getBackButtonLabel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getMentoringLicenseType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getTipsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.mentoringLicense (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setTankmanName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getNationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getFreeXpType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setIsCurrentTankmanHasLowEfficiency (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setIsAnyTankmanHasPerkLimit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.freeXp (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getIsWholeCrewHasPerkLimit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getIsCurrentTankmanHasPerkLimit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getIsAnyTankmanHasPerkLimit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setIsCurrentTankmanHasPerkLimit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getLearningResultsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setNationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getBooksType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.books (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.setIsWholeCrewHasPerkLimit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getTankmanName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.tips (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.learningResults (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.QuickTrainingViewModel.getIsCurrentTankmanHasLowEfficiency (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.components.component_base_model.ComponentBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel.getItemsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel.getItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel.setItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.crew.quick_training.quick_training_view_model.TipsListComponentModel._initialize (Runtime class dictionary)