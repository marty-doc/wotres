# Weather

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Weather
- **Objects:** 39
- **Updated:** 2026-12-02 10:57:11

## Objects

### Weather

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/Weather.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "Listenable", 
    "Math", 
    "Personality", 
    "ResMgr", 
    "Weather", 
    "WeatherSystem", 
    "absolute_import", 
    "fini", 
    "makeCallbackWeak", 
    "print_function", 
    "random", 
    "s_weather", 
    "traceback", 
    "weather", 
    "weatherXML"
  ]
}

### Weather.Listenable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "addListener", 
    "removeListener"
  ], 
  "bases": []
}

### Weather.Listenable.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Listenable"
}

**Additional Topics:** Events and Handlers

### Weather.Listenable.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Listenable"
}

**Additional Topics:** Events and Handlers

### Weather.Weather

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_animateValue", 
    "_animateVector4", 
    "_onSystemSummoned", 
    "_randomWeather", 
    "_setFadeSpeed", 
    "_systemReadySummon", 
    "_weatherSystemsForCurrentSpace", 
    "ambient", 
    "fog", 
    "isWeatherRandom", 
    "newSystemByName", 
    "nextWeatherSystem", 
    "onChangeSpace", 
    "override", 
    "rain", 
    "summon", 
    "sun", 
    "toggleRandomWeather", 
    "windGustiness", 
    "windSpeed"
  ], 
  "bases": [
    "Listener.Listenable"
  ]
}

### Weather.Weather._animateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, v4a, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather._animateVector4

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v4a, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather._onSystemSummoned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

**Additional Topics:** Platform and System Integration

### Weather.Weather._randomWeather

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather._setFadeSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

**Additional Topics:** Vehicle Physics and Movement

### Weather.Weather._systemReadySummon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, system, immediate, resummon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

**Additional Topics:** Platform and System Integration

### Weather.Weather._weatherSystemsForCurrentSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

**Additional Topics:** Platform and System Integration

### Weather.Weather.ambient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.fog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.isWeatherRandom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.newSystemByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, systemName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

**Additional Topics:** Platform and System Integration

### Weather.Weather.nextWeatherSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

**Additional Topics:** Platform and System Integration

### Weather.Weather.onChangeSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.override

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.rain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.summon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.sun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.toggleRandomWeather

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.windGustiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.windSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.Weather"
}

**Additional Topics:** Vehicle Physics and Movement

### Weather.WeatherSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_fogAmount", 
    "_loadSkyBoxes", 
    "_onLoadSkyBoxes", 
    "_unload", 
    "edReloadSkyBoxes", 
    "edUnloadSkyBoxes", 
    "fadeIn", 
    "prepareResources", 
    "setFadeSpeed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### Weather.WeatherSystem._fogAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.WeatherSystem"
}

**Additional Topics:** Platform and System Integration

### Weather.WeatherSystem._loadSkyBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.WeatherSystem"
}

**Additional Topics:** Platform and System Integration

### Weather.WeatherSystem._onLoadSkyBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resourceRef)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.WeatherSystem"
}

**Additional Topics:** Platform and System Integration

### Weather.WeatherSystem._unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.WeatherSystem"
}

**Additional Topics:** Platform and System Integration

### Weather.WeatherSystem.edReloadSkyBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.WeatherSystem"
}

**Additional Topics:** Platform and System Integration

### Weather.WeatherSystem.edUnloadSkyBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.WeatherSystem"
}

**Additional Topics:** Platform and System Integration

### Weather.WeatherSystem.fadeIn

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.WeatherSystem"
}

**Additional Topics:** Platform and System Integration

### Weather.WeatherSystem.prepareResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.WeatherSystem"
}

**Additional Topics:** Resources and Configuration, Platform and System Integration

### Weather.WeatherSystem.setFadeSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Weather.WeatherSystem"
}

**Additional Topics:** Platform and System Integration, Vehicle Physics and Movement

### Weather.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Weather.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### Weather.s_weather

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### Weather.weather

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- Weather.WeatherSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Weather.WeatherSystem - **DECLARES_METHOD** -> Weather.WeatherSystem._onLoadSkyBoxes (Runtime class dictionary)
- Weather.WeatherSystem - **DECLARES_METHOD** -> Weather.WeatherSystem._unload (Runtime class dictionary)
- Weather.WeatherSystem - **DECLARES_METHOD** -> Weather.WeatherSystem.edUnloadSkyBoxes (Runtime class dictionary)
- Weather.WeatherSystem - **DECLARES_METHOD** -> Weather.WeatherSystem.setFadeSpeed (Runtime class dictionary)
- Weather.WeatherSystem - **DECLARES_METHOD** -> Weather.WeatherSystem.fadeIn (Runtime class dictionary)
- Weather.WeatherSystem - **DECLARES_METHOD** -> Weather.WeatherSystem.edReloadSkyBoxes (Runtime class dictionary)
- Weather.WeatherSystem - **DECLARES_METHOD** -> Weather.WeatherSystem._loadSkyBoxes (Runtime class dictionary)
- Weather.WeatherSystem - **DECLARES_METHOD** -> Weather.WeatherSystem._fogAmount (Runtime class dictionary)
- Weather.WeatherSystem - **DECLARES_METHOD** -> Weather.WeatherSystem.prepareResources (Runtime class dictionary)
- Weather - **IMPORTS** -> Math (Runtime module namespace reference)
- Weather.Listenable - **DECLARES_METHOD** -> Weather.Listenable.addListener (Runtime class dictionary)
- Weather.Listenable - **DECLARES_METHOD** -> Weather.Listenable.removeListener (Runtime class dictionary)
- Weather - **IMPORTS** -> traceback (Runtime module namespace reference)
- Weather - **IMPORTS** -> random (Runtime module namespace reference)
- Weather.Weather - **INHERITS** -> Listener.Listenable (Runtime class __bases__)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather._randomWeather (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.windGustiness (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.toggleRandomWeather (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.isWeatherRandom (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather._weatherSystemsForCurrentSpace (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather._animateVector4 (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.fog (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather._setFadeSpeed (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.onChangeSpace (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.summon (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.windSpeed (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.nextWeatherSystem (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.rain (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather._animateValue (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather._systemReadySummon (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.sun (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.override (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.newSystemByName (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather.ambient (Runtime class dictionary)
- Weather.Weather - **DECLARES_METHOD** -> Weather.Weather._onSystemSummoned (Runtime class dictionary)
- Weather - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- Weather - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- Weather - **IMPORTS** -> game (Runtime module namespace reference)