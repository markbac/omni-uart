# Hardware Protocol Specification: IoTMultiSensor

**Version**: `1.0.0`  
**Author**: OmniUART  
**Physical Layer**: `115200 bps, 8N1.0`  
**Framing**: `binary`  
**Integrity Algorithm**: `crc16_ccitt_false`  

> 📄 **AsyncAPI Artifacts**: Download [AsyncAPI 2.6.0 YAML](asyncapi/iot_multi_sensor.yaml) | View [Interactive AsyncAPI HTML Docs](asyncapi/iot_multi_sensor.html)

## Description
Demonstration indoor sensor: climate, air quality, presence, light, sound, display, firmware update and logs

## Command Catalog & Message Signatures

### Category: IDENTITY

#### `get_device_name` (Command ID: `0x10`) - A name of your choice

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `device_name` | `string` | - |

#### `set_device_name` (Command ID: `0x20`) - A name of your choice

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `device_name` | `string` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_serial_number` (Command ID: `0x10`) - Factory serial number

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `serial_number` | `string` | - |

#### `get_model` (Command ID: `0x10`) - Model

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `model` | `string` | - |

#### `get_firmware_version` (Command ID: `0x10`) - Installed firmware

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `firmware_version` | `string` | - |

#### `get_hardware_version` (Command ID: `0x10`) - Circuit board version

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `hardware_version` | `string` | - |

#### `get_location` (Command ID: `0x10`) - Where the sensor is

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `location` | `string` | - |

#### `set_location` (Command ID: `0x20`) - Where the sensor is

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `location` | `string` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: UI:HEADER

#### `get_device_name` (Command ID: `0x10`) - A name of your choice

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `device_name` | `string` | - |

#### `set_device_name` (Command ID: `0x20`) - A name of your choice

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `device_name` | `string` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_serial_number` (Command ID: `0x10`) - Factory serial number

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `serial_number` | `string` | - |

#### `get_firmware_version` (Command ID: `0x10`) - Installed firmware

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `firmware_version` | `string` | - |

#### `get_air_quality` (Command ID: `0x10`) - The worst of the readings in this group

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `air_quality` | `enum` | - |

### Category: CLIMATE

#### `get_temperature` (Command ID: `0x10`) - Air temperature

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `temperature` | `float32` | °C |

#### `get_humidity` (Command ID: `0x10`) - Relative humidity

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `humidity` | `float32` | % |

#### `get_pressure` (Command ID: `0x10`) - Air pressure

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `pressure` | `float32` | hPa |

#### `get_dew_point` (Command ID: `0x10`) - Calculated from temperature and humidity

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `dew_point` | `float32` | °C |

#### `get_temperature_offset` (Command ID: `0x10`) - Added to each temperature reading

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `temperature_offset` | `float32` | °C |

#### `set_temperature_offset` (Command ID: `0x20`) - Added to each temperature reading

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `temperature_offset` | `float32` | °C | [-5.0, 5.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_humidity_offset` (Command ID: `0x10`) - Added to each humidity reading

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `humidity_offset` | `float32` | % |

#### `set_humidity_offset` (Command ID: `0x20`) - Added to each humidity reading

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `humidity_offset` | `float32` | % | [-10.0, 10.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: AIR QUALITY

#### `get_air_quality` (Command ID: `0x10`) - The worst of the readings in this group

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `air_quality` | `enum` | - |

#### `get_co2` (Command ID: `0x10`) - Carbon dioxide

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `co2` | `uint16` | ppm |

#### `get_voc_index` (Command ID: `0x10`) - Volatile organic compounds, 100 is normal

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `voc_index` | `uint16` | - |

#### `get_nox_index` (Command ID: `0x10`) - Nitrogen oxides, 1 is normal

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `nox_index` | `uint16` | - |

#### `get_particles` (Command ID: `0x10`) - Particles in the air

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `pm1` | `float32` | µg/m³ |
| `pm2_5` | `float32` | µg/m³ |
| `pm10` | `float32` | µg/m³ |

#### `get_co2_alarm_limit` (Command ID: `0x10`) - The alarm starts at this level

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `co2_alarm_limit` | `uint16` | ppm |

#### `set_co2_alarm_limit` (Command ID: `0x20`) - The alarm starts at this level

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `co2_alarm_limit` | `uint16` | ppm | [600.0, 5000.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_fan_mode` (Command ID: `0x10`) - The fan that moves air past the particle sensor

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `fan_mode` | `enum` | - |

#### `set_fan_mode` (Command ID: `0x20`) - The fan that moves air past the particle sensor

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `fan_mode` | `enum` | - | - | `{0: 'Off', 1: 'Automatic', 2: 'Always on'}` |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `calibrate_co2` (Command ID: `0x20`) - Set the CO2 sensor to outdoor air

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `3000 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: PRESENCE

#### `get_presence` (Command ID: `0x10`) - Somebody is in the room

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `presence` | `enum` | - |

#### `get_movement` (Command ID: `0x10`) - How the person moves

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `movement` | `enum` | - |

#### `get_distance` (Command ID: `0x10`) - To the nearest person

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `distance` | `float32` | m |

#### `get_people_count` (Command ID: `0x10`) - People in the room

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `people_count` | `uint8` | - |

#### `get_breathing_rate` (Command ID: `0x10`) - Of a person who sits still, or 0

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `breathing_rate` | `uint8` | per minute |

#### `get_presence_sensitivity` (Command ID: `0x10`) - Higher finds smaller movements

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `presence_sensitivity` | `uint8` | % |

#### `set_presence_sensitivity` (Command ID: `0x20`) - Higher finds smaller movements

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `presence_sensitivity` | `uint8` | % | [0.0, 100.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_detection_range` (Command ID: `0x10`) - People further away are ignored

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `detection_range` | `float32` | m |

#### `set_detection_range` (Command ID: `0x20`) - People further away are ignored

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `detection_range` | `float32` | m | [0.5, 8.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_empty_delay` (Command ID: `0x10`) - Time without a person before the room is empty

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `empty_delay` | `uint16` | s |

#### `set_empty_delay` (Command ID: `0x20`) - Time without a person before the room is empty

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `empty_delay` | `uint16` | s | [5.0, 3600.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: LIGHT AND SOUND

#### `get_light_level` (Command ID: `0x10`) - Light in the room

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `light_level` | `float32` | lx |

#### `get_colour_temperature` (Command ID: `0x10`) - Colour of the light

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `colour_temperature` | `uint16` | K |

#### `get_sound_level` (Command ID: `0x10`) - Sound in the room. No sound is recorded.

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `sound_level` | `float32` | dB |

#### `get_status_light` (Command ID: `0x10`) - The light on the front

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `status_light` | `enum` | - |

#### `set_status_light` (Command ID: `0x20`) - The light on the front

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `status_light` | `enum` | - | - | `{0: 'Off', 1: 'Dim', 2: 'Bright'}` |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_status_light_colour` (Command ID: `0x10`) - Red, green and blue

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `red` | `uint8` | - |
| `green` | `uint8` | - |
| `blue` | `uint8` | - |

#### `set_status_light_colour` (Command ID: `0x20`) - Red, green and blue

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `red` | `uint8` | - | [0.0, 255.0] | - |
| `green` | `uint8` | - | [0.0, 255.0] | - |
| `blue` | `uint8` | - | [0.0, 255.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: TIME

#### `get_clock` (Command ID: `0x10`) - The sensor's clock

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `clock` | `uint32` | seconds since 1970-01-01 |

#### `set_clock` (Command ID: `0x20`) - The sensor's clock

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `clock` | `uint32` | seconds since 1970-01-01 | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_time_zone_hours` (Command ID: `0x10`) - Hours from UTC

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `time_zone_hours` | `int8` | - |

#### `set_time_zone_hours` (Command ID: `0x20`) - Hours from UTC

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `time_zone_hours` | `int8` | - | [-12.0, 14.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_time_zone_minutes` (Command ID: `0x10`) - Minutes added to the hours

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `time_zone_minutes` | `int8` | - |

#### `set_time_zone_minutes` (Command ID: `0x20`) - Minutes added to the hours

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `time_zone_minutes` | `int8` | - | [0.0, 59.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_uptime` (Command ID: `0x10`) - Since the last restart

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `uptime` | `uint32` | s |

### Category: UI:CLOCK

#### `get_clock` (Command ID: `0x10`) - The sensor's clock

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `clock` | `uint32` | seconds since 1970-01-01 |

#### `set_clock` (Command ID: `0x20`) - The sensor's clock

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `clock` | `uint32` | seconds since 1970-01-01 | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: UI:UTC-OFFSET-HOURS

#### `get_time_zone_hours` (Command ID: `0x10`) - Hours from UTC

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `time_zone_hours` | `int8` | - |

### Category: UI:UTC-OFFSET-MINUTES

#### `get_time_zone_minutes` (Command ID: `0x10`) - Minutes added to the hours

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `time_zone_minutes` | `int8` | - |

### Category: DISPLAY

#### `get_display_brightness` (Command ID: `0x10`) - Backlight

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `display_brightness` | `uint8` | % |

#### `set_display_brightness` (Command ID: `0x20`) - Backlight

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `display_brightness` | `uint8` | % | [0.0, 100.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_temperature_unit` (Command ID: `0x10`) - On the sensor's own display

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `temperature_unit` | `enum` | - |

#### `set_temperature_unit` (Command ID: `0x20`) - On the sensor's own display

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `temperature_unit` | `enum` | - | - | `{0: 'Celsius', 1: 'Fahrenheit'}` |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_display_text` (Command ID: `0x10`) - What the display shows now

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `line_1` | `string` | - |
| `line_2` | `string` | - |

#### `press_button` (Command ID: `0x20`) - The same as a press of the button on the sensor. A: next page, long: change the unit. B: page before, long: silence the alarm.

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `button` | `enum` | - | - | `{0: 'A', 1: 'B'}` |
| `press` | `enum` | - | - | `{0: 'Short', 1: 'Long'}` |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: UI:LCD

#### `get_display_text` (Command ID: `0x10`) - What the display shows now

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `line_1` | `string` | - |
| `line_2` | `string` | - |

### Category: UI:BUTTON

#### `press_button` (Command ID: `0x20`) - The same as a press of the button on the sensor. A: next page, long: change the unit. B: page before, long: silence the alarm.

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `button` | `enum` | - | - | `{0: 'A', 1: 'B'}` |
| `press` | `enum` | - | - | `{0: 'Short', 1: 'Long'}` |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: ALARMS

#### `get_alarm_state` (Command ID: `0x10`) - The alarm that is active

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `alarm_state` | `enum` | - |

#### `get_temperature_alarm_limit` (Command ID: `0x10`) - The alarm starts at this temperature

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `temperature_alarm_limit` | `float32` | °C |

#### `set_temperature_alarm_limit` (Command ID: `0x20`) - The alarm starts at this temperature

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `temperature_alarm_limit` | `float32` | °C | [-20.0, 60.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_alarm_sound` (Command ID: `0x10`) - Sound the buzzer in an alarm

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `alarm_sound` | `enum` | - |

#### `set_alarm_sound` (Command ID: `0x20`) - Sound the buzzer in an alarm

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `alarm_sound` | `enum` | - | - | `{0: 'Off', 1: 'On'}` |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_alarm_volume` (Command ID: `0x10`) - Buzzer volume

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `alarm_volume` | `uint8` | % |

#### `set_alarm_volume` (Command ID: `0x20`) - Buzzer volume

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `alarm_volume` | `uint8` | % | [0.0, 100.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `test_buzzer` (Command ID: `0x20`) - Sound the buzzer for one second

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `3000 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: POWER

#### `get_battery_level` (Command ID: `0x10`) - Charge that is left

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `battery_level` | `uint8` | % |

#### `get_battery_voltage` (Command ID: `0x10`) - Battery voltage

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `battery_voltage` | `float32` | V |

#### `get_power_source` (Command ID: `0x10`) - What powers the sensor now

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `power_source` | `enum` | - |

#### `get_low_power_mode` (Command ID: `0x10`) - Measure less often to save the battery

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `low_power_mode` | `enum` | - |

#### `set_low_power_mode` (Command ID: `0x20`) - Measure less often to save the battery

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `low_power_mode` | `enum` | - | - | `{0: 'Off', 1: 'On'}` |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_measurement_interval` (Command ID: `0x10`) - Time between measurements

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `measurement_interval` | `uint16` | s |

#### `set_measurement_interval` (Command ID: `0x20`) - Time between measurements

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `measurement_interval` | `uint16` | s | [1.0, 3600.0] | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: NETWORK

#### `get_wifi_name` (Command ID: `0x10`) - Wi-Fi network

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `wifi_name` | `string` | - |

#### `set_wifi_name` (Command ID: `0x20`) - Wi-Fi network

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `wifi_name` | `string` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `set_wifi_password` (Command ID: `0x20`) - Can be written, but never read back

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `wifi_password` | `string` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_signal_strength` (Command ID: `0x10`) - Wi-Fi signal

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `signal_strength` | `int8` | dBm |

#### `get_ip_address` (Command ID: `0x10`) - Given by the network

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `ip_address` | `string` | - |

#### `get_server_address` (Command ID: `0x10`) - Where the readings go

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `server_address` | `string` | - |

#### `set_server_address` (Command ID: `0x20`) - Where the readings go

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `server_address` | `string` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_automatic_reports` (Command ID: `0x10`) - Send an air_report message by itself, at most every 5 seconds

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `automatic_reports` | `enum` | - |

#### `set_automatic_reports` (Command ID: `0x20`) - Send an air_report message by itself, at most every 5 seconds

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `automatic_reports` | `enum` | - | - | `{0: 'Off', 1: 'On'}` |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: SECURITY

#### `get_settings_lock` (Command ID: `0x10`) - When locked, the sensor refuses every other change

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `settings_lock` | `enum` | - |

#### `set_settings_lock` (Command ID: `0x20`) - When locked, the sensor refuses every other change

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `settings_lock` | `enum` | - | - | `{0: 'Unlocked', 1: 'Locked'}` |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `get_server_certificate` (Command ID: `0x10`) - Certificate of the server, in several packets

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `packet` | `bytes` | - |

#### `set_server_certificate` (Command ID: `0x20`) - Certificate of the server, in several packets

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `packet` | `bytes` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: FIRMWARE UPDATE

#### `allow_update` (Command ID: `0x20`) - Step 1: open the update window

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `3000 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `erase_update_storage` (Command ID: `0x20`) - Step 2: make room for the new image

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `3000 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `write_firmware_image` (Command ID: `0x20`) - Step 3: the new image, in blocks of 256 bytes

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |
| `offset` | `uint32` | - | - | - |
| `data` | `bytes` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `install_firmware` (Command ID: `0x20`) - Step 4: start the new image

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `3000 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: UI:RESTARTS

#### `install_firmware` (Command ID: `0x20`) - Step 4: start the new image

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `3000 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `restart` (Command ID: `0x20`) - Restart the sensor

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `3000 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: LOGS

#### `get_event_log_size` (Command ID: `0x10`) - Also starts the log from the beginning

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `size` | `uint32` | bytes |

#### `read_event_log` (Command ID: `0x10`) - The next part of the log

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `data` | `bytes` | - |

#### `clear_event_log` (Command ID: `0x20`) - Erase the log

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `3000 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

### Category: TEST AND RESET

#### `get_self_test_result` (Command ID: `0x10`) - Result of the last self-test

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `500 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `self_test_result` | `enum` | - |

#### `run_self_test` (Command ID: `0x20`) - Check every sensor

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `3000 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `restart` (Command ID: `0x20`) - Restart the sensor

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `3000 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

#### `factory_reset` (Command ID: `0x20`) - Return to the settings from the factory

| Parameter | Type | Unit | Range / Constraints | Options |
| :--- | :--- | :--- | :--- | :--- |
| `item` | `uint16` | - | - | - |

**Expected Response Payload** (Timeout: `3000 ms`):

| Field Name | Type | Unit |
| :--- | :--- | :--- |

## Device-Initiated Messages

#### `air_report` (Message ID: `0x70`) - Sent by the sensor itself when automatic reports are on

| Field Name | Type | Unit |
| :--- | :--- | :--- |
| `temperature` | `float32` | °C |
| `humidity` | `float32` | % |
| `co2` | `uint16` | ppm |
| `presence` | `enum` | - |

## Formal AsyncAPI 2.6.0 Specification

```yaml
asyncapi: 2.6.0
info:
  title: IoTMultiSensor
  version: 1.0.0
  description: 'Demonstration indoor sensor: climate, air quality, presence, light,
    sound, display, firmware update and logs'
  contact:
    name: OmniUART
servers:
  serial_link:
    url: serial://tty/115200
    protocol: serial
    description: Physical UART Transport (115200 bps, 8N1.0)
    bindings:
      serial:
        baudRate: 115200
        dataBits: 8
        parity: none
        stopBits: 1.0
        framingType: binary
        integrity: crc16_ccitt_false
x-omniuart:
  version: '1.0'
  schema_version: 1.0.0
  metadata:
    description: 'Demonstration indoor sensor: climate, air quality, presence, light,
      sound, display, firmware update and logs'
    author: OmniUART
  serial:
    baudrate: 115200
  framing:
    type: binary
    header:
    - 195
    - 60
    length:
      type: uint16
      endian: big
      includes: payload_only
    command_id:
      type: uint8
      endian: little
    integrity:
      algorithm: crc16_ccitt_false
      refin: false
      refout: false
      xorout: 0
      endian: big
      covers: after_header
      transform: none
      carry_wrap: false
  error_replies:
  - id: 225
    name: UNKNOWN_ITEM
    description: The sensor does not know this item.
  - id: 226
    name: LOCKED
    description: The settings are locked. Unlock them in the Security group first.
  - id: 227
    name: BAD_VALUE
    description: The value is out of range.
  - id: 228
    name: NOT_NOW
    description: This is not allowed now. Check the steps before it.
  multipart:
  - name: server certificate
    max_data_per_packet: 128
    max_data_first_packet: 124
    message_crc:
      algorithm: crc16_ccitt_false
    write:
      first:
      - name: packet_number
        type: uint8
      - name: total_length
        type: uint16
        endian: big
      - name: message_crc
        type: uint16
        endian: big
      - name: data
        type: bytes
      next:
      - name: packet_number
        type: uint8
      - name: data
        type: bytes
      commands:
      - set_server_certificate
    read:
      first:
      - name: packet_number
        type: uint8
      - name: total_length
        type: uint16
        endian: big
      - name: message_crc
        type: uint16
        endian: big
      - name: data
        type: bytes
      next:
      - name: packet_number
        type: uint8
      - name: data
        type: bytes
      commands:
      - get_server_certificate
  block_transfers:
  - name: firmware image
    direction: write
    command: write_firmware_image
    block_size: 256
    pad: 255
  - name: event log
    direction: read
    command: read_event_log
    size_command: get_event_log_size
channels:
  omniuart/cmd/get_device_name:
    publish:
      summary: 'Send command get_device_name (ID: 0x10)'
      description: A name of your choice
      message:
        name: get_device_name_Message
        title: get_device_name Command
        description: A name of your choice
        payload:
          $ref: '#/components/schemas/get_device_name_Request'
        x-omniuart:
          kind: command
          name: get_device_name
          id: 16
          safety: read_only
          tags:
          - Identity
          - ui:header
  omniuart/resp/get_device_name:
    subscribe:
      summary: Receive response for get_device_name
      description: Decoded async payload stream from device after command get_device_name
      message:
        name: get_device_name_Response_Message
        title: get_device_name Response
        payload:
          $ref: '#/components/schemas/get_device_name_Response'
        x-omniuart:
          kind: response
          command: get_device_name
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_device_name:
    publish:
      summary: 'Send command set_device_name (ID: 0x20)'
      description: A name of your choice
      message:
        name: set_device_name_Message
        title: set_device_name Command
        description: A name of your choice
        payload:
          $ref: '#/components/schemas/set_device_name_Request'
        x-omniuart:
          kind: command
          name: set_device_name
          id: 32
          safety: idempotent
          tags:
          - Identity
          - ui:header
  omniuart/resp/set_device_name:
    subscribe:
      summary: Receive response for set_device_name
      description: Decoded async payload stream from device after command set_device_name
      message:
        name: set_device_name_Response_Message
        title: set_device_name Response
        payload:
          $ref: '#/components/schemas/set_device_name_Response'
        x-omniuart:
          kind: response
          command: set_device_name
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_serial_number:
    publish:
      summary: 'Send command get_serial_number (ID: 0x10)'
      description: Factory serial number
      message:
        name: get_serial_number_Message
        title: get_serial_number Command
        description: Factory serial number
        payload:
          $ref: '#/components/schemas/get_serial_number_Request'
        x-omniuart:
          kind: command
          name: get_serial_number
          id: 16
          safety: read_only
          tags:
          - Identity
          - ui:header
  omniuart/resp/get_serial_number:
    subscribe:
      summary: Receive response for get_serial_number
      description: Decoded async payload stream from device after command get_serial_number
      message:
        name: get_serial_number_Response_Message
        title: get_serial_number Response
        payload:
          $ref: '#/components/schemas/get_serial_number_Response'
        x-omniuart:
          kind: response
          command: get_serial_number
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_model:
    publish:
      summary: 'Send command get_model (ID: 0x10)'
      description: Model
      message:
        name: get_model_Message
        title: get_model Command
        description: Model
        payload:
          $ref: '#/components/schemas/get_model_Request'
        x-omniuart:
          kind: command
          name: get_model
          id: 16
          safety: read_only
          tags:
          - Identity
  omniuart/resp/get_model:
    subscribe:
      summary: Receive response for get_model
      description: Decoded async payload stream from device after command get_model
      message:
        name: get_model_Response_Message
        title: get_model Response
        payload:
          $ref: '#/components/schemas/get_model_Response'
        x-omniuart:
          kind: response
          command: get_model
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_firmware_version:
    publish:
      summary: 'Send command get_firmware_version (ID: 0x10)'
      description: Installed firmware
      message:
        name: get_firmware_version_Message
        title: get_firmware_version Command
        description: Installed firmware
        payload:
          $ref: '#/components/schemas/get_firmware_version_Request'
        x-omniuart:
          kind: command
          name: get_firmware_version
          id: 16
          safety: read_only
          tags:
          - Identity
          - ui:header
  omniuart/resp/get_firmware_version:
    subscribe:
      summary: Receive response for get_firmware_version
      description: Decoded async payload stream from device after command get_firmware_version
      message:
        name: get_firmware_version_Response_Message
        title: get_firmware_version Response
        payload:
          $ref: '#/components/schemas/get_firmware_version_Response'
        x-omniuart:
          kind: response
          command: get_firmware_version
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_hardware_version:
    publish:
      summary: 'Send command get_hardware_version (ID: 0x10)'
      description: Circuit board version
      message:
        name: get_hardware_version_Message
        title: get_hardware_version Command
        description: Circuit board version
        payload:
          $ref: '#/components/schemas/get_hardware_version_Request'
        x-omniuart:
          kind: command
          name: get_hardware_version
          id: 16
          safety: read_only
          tags:
          - Identity
  omniuart/resp/get_hardware_version:
    subscribe:
      summary: Receive response for get_hardware_version
      description: Decoded async payload stream from device after command get_hardware_version
      message:
        name: get_hardware_version_Response_Message
        title: get_hardware_version Response
        payload:
          $ref: '#/components/schemas/get_hardware_version_Response'
        x-omniuart:
          kind: response
          command: get_hardware_version
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_location:
    publish:
      summary: 'Send command get_location (ID: 0x10)'
      description: Where the sensor is
      message:
        name: get_location_Message
        title: get_location Command
        description: Where the sensor is
        payload:
          $ref: '#/components/schemas/get_location_Request'
        x-omniuart:
          kind: command
          name: get_location
          id: 16
          safety: read_only
          tags:
          - Identity
  omniuart/resp/get_location:
    subscribe:
      summary: Receive response for get_location
      description: Decoded async payload stream from device after command get_location
      message:
        name: get_location_Response_Message
        title: get_location Response
        payload:
          $ref: '#/components/schemas/get_location_Response'
        x-omniuart:
          kind: response
          command: get_location
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_location:
    publish:
      summary: 'Send command set_location (ID: 0x20)'
      description: Where the sensor is
      message:
        name: set_location_Message
        title: set_location Command
        description: Where the sensor is
        payload:
          $ref: '#/components/schemas/set_location_Request'
        x-omniuart:
          kind: command
          name: set_location
          id: 32
          safety: idempotent
          tags:
          - Identity
  omniuart/resp/set_location:
    subscribe:
      summary: Receive response for set_location
      description: Decoded async payload stream from device after command set_location
      message:
        name: set_location_Response_Message
        title: set_location Response
        payload:
          $ref: '#/components/schemas/set_location_Response'
        x-omniuart:
          kind: response
          command: set_location
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_temperature:
    publish:
      summary: 'Send command get_temperature (ID: 0x10)'
      description: Air temperature
      message:
        name: get_temperature_Message
        title: get_temperature Command
        description: Air temperature
        payload:
          $ref: '#/components/schemas/get_temperature_Request'
        x-omniuart:
          kind: command
          name: get_temperature
          id: 16
          safety: read_only
          tags:
          - Climate
  omniuart/resp/get_temperature:
    subscribe:
      summary: Receive response for get_temperature
      description: Decoded async payload stream from device after command get_temperature
      message:
        name: get_temperature_Response_Message
        title: get_temperature Response
        payload:
          $ref: '#/components/schemas/get_temperature_Response'
        x-omniuart:
          kind: response
          command: get_temperature
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_humidity:
    publish:
      summary: 'Send command get_humidity (ID: 0x10)'
      description: Relative humidity
      message:
        name: get_humidity_Message
        title: get_humidity Command
        description: Relative humidity
        payload:
          $ref: '#/components/schemas/get_humidity_Request'
        x-omniuart:
          kind: command
          name: get_humidity
          id: 16
          safety: read_only
          tags:
          - Climate
  omniuart/resp/get_humidity:
    subscribe:
      summary: Receive response for get_humidity
      description: Decoded async payload stream from device after command get_humidity
      message:
        name: get_humidity_Response_Message
        title: get_humidity Response
        payload:
          $ref: '#/components/schemas/get_humidity_Response'
        x-omniuart:
          kind: response
          command: get_humidity
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_pressure:
    publish:
      summary: 'Send command get_pressure (ID: 0x10)'
      description: Air pressure
      message:
        name: get_pressure_Message
        title: get_pressure Command
        description: Air pressure
        payload:
          $ref: '#/components/schemas/get_pressure_Request'
        x-omniuart:
          kind: command
          name: get_pressure
          id: 16
          safety: read_only
          tags:
          - Climate
  omniuart/resp/get_pressure:
    subscribe:
      summary: Receive response for get_pressure
      description: Decoded async payload stream from device after command get_pressure
      message:
        name: get_pressure_Response_Message
        title: get_pressure Response
        payload:
          $ref: '#/components/schemas/get_pressure_Response'
        x-omniuart:
          kind: response
          command: get_pressure
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_dew_point:
    publish:
      summary: 'Send command get_dew_point (ID: 0x10)'
      description: Calculated from temperature and humidity
      message:
        name: get_dew_point_Message
        title: get_dew_point Command
        description: Calculated from temperature and humidity
        payload:
          $ref: '#/components/schemas/get_dew_point_Request'
        x-omniuart:
          kind: command
          name: get_dew_point
          id: 16
          safety: read_only
          tags:
          - Climate
  omniuart/resp/get_dew_point:
    subscribe:
      summary: Receive response for get_dew_point
      description: Decoded async payload stream from device after command get_dew_point
      message:
        name: get_dew_point_Response_Message
        title: get_dew_point Response
        payload:
          $ref: '#/components/schemas/get_dew_point_Response'
        x-omniuart:
          kind: response
          command: get_dew_point
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_temperature_offset:
    publish:
      summary: 'Send command get_temperature_offset (ID: 0x10)'
      description: Added to each temperature reading
      message:
        name: get_temperature_offset_Message
        title: get_temperature_offset Command
        description: Added to each temperature reading
        payload:
          $ref: '#/components/schemas/get_temperature_offset_Request'
        x-omniuart:
          kind: command
          name: get_temperature_offset
          id: 16
          safety: read_only
          tags:
          - Climate
  omniuart/resp/get_temperature_offset:
    subscribe:
      summary: Receive response for get_temperature_offset
      description: Decoded async payload stream from device after command get_temperature_offset
      message:
        name: get_temperature_offset_Response_Message
        title: get_temperature_offset Response
        payload:
          $ref: '#/components/schemas/get_temperature_offset_Response'
        x-omniuart:
          kind: response
          command: get_temperature_offset
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_temperature_offset:
    publish:
      summary: 'Send command set_temperature_offset (ID: 0x20)'
      description: Added to each temperature reading
      message:
        name: set_temperature_offset_Message
        title: set_temperature_offset Command
        description: Added to each temperature reading
        payload:
          $ref: '#/components/schemas/set_temperature_offset_Request'
        x-omniuart:
          kind: command
          name: set_temperature_offset
          id: 32
          safety: idempotent
          tags:
          - Climate
  omniuart/resp/set_temperature_offset:
    subscribe:
      summary: Receive response for set_temperature_offset
      description: Decoded async payload stream from device after command set_temperature_offset
      message:
        name: set_temperature_offset_Response_Message
        title: set_temperature_offset Response
        payload:
          $ref: '#/components/schemas/set_temperature_offset_Response'
        x-omniuart:
          kind: response
          command: set_temperature_offset
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_humidity_offset:
    publish:
      summary: 'Send command get_humidity_offset (ID: 0x10)'
      description: Added to each humidity reading
      message:
        name: get_humidity_offset_Message
        title: get_humidity_offset Command
        description: Added to each humidity reading
        payload:
          $ref: '#/components/schemas/get_humidity_offset_Request'
        x-omniuart:
          kind: command
          name: get_humidity_offset
          id: 16
          safety: read_only
          tags:
          - Climate
  omniuart/resp/get_humidity_offset:
    subscribe:
      summary: Receive response for get_humidity_offset
      description: Decoded async payload stream from device after command get_humidity_offset
      message:
        name: get_humidity_offset_Response_Message
        title: get_humidity_offset Response
        payload:
          $ref: '#/components/schemas/get_humidity_offset_Response'
        x-omniuart:
          kind: response
          command: get_humidity_offset
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_humidity_offset:
    publish:
      summary: 'Send command set_humidity_offset (ID: 0x20)'
      description: Added to each humidity reading
      message:
        name: set_humidity_offset_Message
        title: set_humidity_offset Command
        description: Added to each humidity reading
        payload:
          $ref: '#/components/schemas/set_humidity_offset_Request'
        x-omniuart:
          kind: command
          name: set_humidity_offset
          id: 32
          safety: idempotent
          tags:
          - Climate
  omniuart/resp/set_humidity_offset:
    subscribe:
      summary: Receive response for set_humidity_offset
      description: Decoded async payload stream from device after command set_humidity_offset
      message:
        name: set_humidity_offset_Response_Message
        title: set_humidity_offset Response
        payload:
          $ref: '#/components/schemas/set_humidity_offset_Response'
        x-omniuart:
          kind: response
          command: set_humidity_offset
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_air_quality:
    publish:
      summary: 'Send command get_air_quality (ID: 0x10)'
      description: The worst of the readings in this group
      message:
        name: get_air_quality_Message
        title: get_air_quality Command
        description: The worst of the readings in this group
        payload:
          $ref: '#/components/schemas/get_air_quality_Request'
        x-omniuart:
          kind: command
          name: get_air_quality
          id: 16
          safety: read_only
          tags:
          - Air quality
          - ui:header
  omniuart/resp/get_air_quality:
    subscribe:
      summary: Receive response for get_air_quality
      description: Decoded async payload stream from device after command get_air_quality
      message:
        name: get_air_quality_Response_Message
        title: get_air_quality Response
        payload:
          $ref: '#/components/schemas/get_air_quality_Response'
        x-omniuart:
          kind: response
          command: get_air_quality
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_co2:
    publish:
      summary: 'Send command get_co2 (ID: 0x10)'
      description: Carbon dioxide
      message:
        name: get_co2_Message
        title: get_co2 Command
        description: Carbon dioxide
        payload:
          $ref: '#/components/schemas/get_co2_Request'
        x-omniuart:
          kind: command
          name: get_co2
          id: 16
          safety: read_only
          tags:
          - Air quality
  omniuart/resp/get_co2:
    subscribe:
      summary: Receive response for get_co2
      description: Decoded async payload stream from device after command get_co2
      message:
        name: get_co2_Response_Message
        title: get_co2 Response
        payload:
          $ref: '#/components/schemas/get_co2_Response'
        x-omniuart:
          kind: response
          command: get_co2
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_voc_index:
    publish:
      summary: 'Send command get_voc_index (ID: 0x10)'
      description: Volatile organic compounds, 100 is normal
      message:
        name: get_voc_index_Message
        title: get_voc_index Command
        description: Volatile organic compounds, 100 is normal
        payload:
          $ref: '#/components/schemas/get_voc_index_Request'
        x-omniuart:
          kind: command
          name: get_voc_index
          id: 16
          safety: read_only
          tags:
          - Air quality
  omniuart/resp/get_voc_index:
    subscribe:
      summary: Receive response for get_voc_index
      description: Decoded async payload stream from device after command get_voc_index
      message:
        name: get_voc_index_Response_Message
        title: get_voc_index Response
        payload:
          $ref: '#/components/schemas/get_voc_index_Response'
        x-omniuart:
          kind: response
          command: get_voc_index
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_nox_index:
    publish:
      summary: 'Send command get_nox_index (ID: 0x10)'
      description: Nitrogen oxides, 1 is normal
      message:
        name: get_nox_index_Message
        title: get_nox_index Command
        description: Nitrogen oxides, 1 is normal
        payload:
          $ref: '#/components/schemas/get_nox_index_Request'
        x-omniuart:
          kind: command
          name: get_nox_index
          id: 16
          safety: read_only
          tags:
          - Air quality
  omniuart/resp/get_nox_index:
    subscribe:
      summary: Receive response for get_nox_index
      description: Decoded async payload stream from device after command get_nox_index
      message:
        name: get_nox_index_Response_Message
        title: get_nox_index Response
        payload:
          $ref: '#/components/schemas/get_nox_index_Response'
        x-omniuart:
          kind: response
          command: get_nox_index
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_particles:
    publish:
      summary: 'Send command get_particles (ID: 0x10)'
      description: Particles in the air
      message:
        name: get_particles_Message
        title: get_particles Command
        description: Particles in the air
        payload:
          $ref: '#/components/schemas/get_particles_Request'
        x-omniuart:
          kind: command
          name: get_particles
          id: 16
          safety: read_only
          tags:
          - Air quality
  omniuart/resp/get_particles:
    subscribe:
      summary: Receive response for get_particles
      description: Decoded async payload stream from device after command get_particles
      message:
        name: get_particles_Response_Message
        title: get_particles Response
        payload:
          $ref: '#/components/schemas/get_particles_Response'
        x-omniuart:
          kind: response
          command: get_particles
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_co2_alarm_limit:
    publish:
      summary: 'Send command get_co2_alarm_limit (ID: 0x10)'
      description: The alarm starts at this level
      message:
        name: get_co2_alarm_limit_Message
        title: get_co2_alarm_limit Command
        description: The alarm starts at this level
        payload:
          $ref: '#/components/schemas/get_co2_alarm_limit_Request'
        x-omniuart:
          kind: command
          name: get_co2_alarm_limit
          id: 16
          safety: read_only
          tags:
          - Air quality
  omniuart/resp/get_co2_alarm_limit:
    subscribe:
      summary: Receive response for get_co2_alarm_limit
      description: Decoded async payload stream from device after command get_co2_alarm_limit
      message:
        name: get_co2_alarm_limit_Response_Message
        title: get_co2_alarm_limit Response
        payload:
          $ref: '#/components/schemas/get_co2_alarm_limit_Response'
        x-omniuart:
          kind: response
          command: get_co2_alarm_limit
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_co2_alarm_limit:
    publish:
      summary: 'Send command set_co2_alarm_limit (ID: 0x20)'
      description: The alarm starts at this level
      message:
        name: set_co2_alarm_limit_Message
        title: set_co2_alarm_limit Command
        description: The alarm starts at this level
        payload:
          $ref: '#/components/schemas/set_co2_alarm_limit_Request'
        x-omniuart:
          kind: command
          name: set_co2_alarm_limit
          id: 32
          safety: idempotent
          tags:
          - Air quality
  omniuart/resp/set_co2_alarm_limit:
    subscribe:
      summary: Receive response for set_co2_alarm_limit
      description: Decoded async payload stream from device after command set_co2_alarm_limit
      message:
        name: set_co2_alarm_limit_Response_Message
        title: set_co2_alarm_limit Response
        payload:
          $ref: '#/components/schemas/set_co2_alarm_limit_Response'
        x-omniuart:
          kind: response
          command: set_co2_alarm_limit
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_fan_mode:
    publish:
      summary: 'Send command get_fan_mode (ID: 0x10)'
      description: The fan that moves air past the particle sensor
      message:
        name: get_fan_mode_Message
        title: get_fan_mode Command
        description: The fan that moves air past the particle sensor
        payload:
          $ref: '#/components/schemas/get_fan_mode_Request'
        x-omniuart:
          kind: command
          name: get_fan_mode
          id: 16
          safety: read_only
          tags:
          - Air quality
  omniuart/resp/get_fan_mode:
    subscribe:
      summary: Receive response for get_fan_mode
      description: Decoded async payload stream from device after command get_fan_mode
      message:
        name: get_fan_mode_Response_Message
        title: get_fan_mode Response
        payload:
          $ref: '#/components/schemas/get_fan_mode_Response'
        x-omniuart:
          kind: response
          command: get_fan_mode
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_fan_mode:
    publish:
      summary: 'Send command set_fan_mode (ID: 0x20)'
      description: The fan that moves air past the particle sensor
      message:
        name: set_fan_mode_Message
        title: set_fan_mode Command
        description: The fan that moves air past the particle sensor
        payload:
          $ref: '#/components/schemas/set_fan_mode_Request'
        x-omniuart:
          kind: command
          name: set_fan_mode
          id: 32
          safety: idempotent
          tags:
          - Air quality
  omniuart/resp/set_fan_mode:
    subscribe:
      summary: Receive response for set_fan_mode
      description: Decoded async payload stream from device after command set_fan_mode
      message:
        name: set_fan_mode_Response_Message
        title: set_fan_mode Response
        payload:
          $ref: '#/components/schemas/set_fan_mode_Response'
        x-omniuart:
          kind: response
          command: set_fan_mode
          timeout_ms: 500
          id: 160
  omniuart/cmd/calibrate_co2:
    publish:
      summary: 'Send command calibrate_co2 (ID: 0x20)'
      description: Set the CO2 sensor to outdoor air
      message:
        name: calibrate_co2_Message
        title: calibrate_co2 Command
        description: Set the CO2 sensor to outdoor air
        payload:
          $ref: '#/components/schemas/calibrate_co2_Request'
        x-omniuart:
          kind: command
          name: calibrate_co2
          id: 32
          safety: mutating
          safety_reason: Put the sensor in fresh outdoor air for 5 minutes first.
            A wrong calibration makes later readings wrong.
          tags:
          - Air quality
  omniuart/resp/calibrate_co2:
    subscribe:
      summary: Receive response for calibrate_co2
      description: Decoded async payload stream from device after command calibrate_co2
      message:
        name: calibrate_co2_Response_Message
        title: calibrate_co2 Response
        payload:
          $ref: '#/components/schemas/calibrate_co2_Response'
        x-omniuart:
          kind: response
          command: calibrate_co2
          timeout_ms: 3000
          id: 160
  omniuart/cmd/get_presence:
    publish:
      summary: 'Send command get_presence (ID: 0x10)'
      description: Somebody is in the room
      message:
        name: get_presence_Message
        title: get_presence Command
        description: Somebody is in the room
        payload:
          $ref: '#/components/schemas/get_presence_Request'
        x-omniuart:
          kind: command
          name: get_presence
          id: 16
          safety: read_only
          tags:
          - Presence
  omniuart/resp/get_presence:
    subscribe:
      summary: Receive response for get_presence
      description: Decoded async payload stream from device after command get_presence
      message:
        name: get_presence_Response_Message
        title: get_presence Response
        payload:
          $ref: '#/components/schemas/get_presence_Response'
        x-omniuart:
          kind: response
          command: get_presence
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_movement:
    publish:
      summary: 'Send command get_movement (ID: 0x10)'
      description: How the person moves
      message:
        name: get_movement_Message
        title: get_movement Command
        description: How the person moves
        payload:
          $ref: '#/components/schemas/get_movement_Request'
        x-omniuart:
          kind: command
          name: get_movement
          id: 16
          safety: read_only
          tags:
          - Presence
  omniuart/resp/get_movement:
    subscribe:
      summary: Receive response for get_movement
      description: Decoded async payload stream from device after command get_movement
      message:
        name: get_movement_Response_Message
        title: get_movement Response
        payload:
          $ref: '#/components/schemas/get_movement_Response'
        x-omniuart:
          kind: response
          command: get_movement
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_distance:
    publish:
      summary: 'Send command get_distance (ID: 0x10)'
      description: To the nearest person
      message:
        name: get_distance_Message
        title: get_distance Command
        description: To the nearest person
        payload:
          $ref: '#/components/schemas/get_distance_Request'
        x-omniuart:
          kind: command
          name: get_distance
          id: 16
          safety: read_only
          tags:
          - Presence
  omniuart/resp/get_distance:
    subscribe:
      summary: Receive response for get_distance
      description: Decoded async payload stream from device after command get_distance
      message:
        name: get_distance_Response_Message
        title: get_distance Response
        payload:
          $ref: '#/components/schemas/get_distance_Response'
        x-omniuart:
          kind: response
          command: get_distance
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_people_count:
    publish:
      summary: 'Send command get_people_count (ID: 0x10)'
      description: People in the room
      message:
        name: get_people_count_Message
        title: get_people_count Command
        description: People in the room
        payload:
          $ref: '#/components/schemas/get_people_count_Request'
        x-omniuart:
          kind: command
          name: get_people_count
          id: 16
          safety: read_only
          tags:
          - Presence
  omniuart/resp/get_people_count:
    subscribe:
      summary: Receive response for get_people_count
      description: Decoded async payload stream from device after command get_people_count
      message:
        name: get_people_count_Response_Message
        title: get_people_count Response
        payload:
          $ref: '#/components/schemas/get_people_count_Response'
        x-omniuart:
          kind: response
          command: get_people_count
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_breathing_rate:
    publish:
      summary: 'Send command get_breathing_rate (ID: 0x10)'
      description: Of a person who sits still, or 0
      message:
        name: get_breathing_rate_Message
        title: get_breathing_rate Command
        description: Of a person who sits still, or 0
        payload:
          $ref: '#/components/schemas/get_breathing_rate_Request'
        x-omniuart:
          kind: command
          name: get_breathing_rate
          id: 16
          safety: read_only
          tags:
          - Presence
  omniuart/resp/get_breathing_rate:
    subscribe:
      summary: Receive response for get_breathing_rate
      description: Decoded async payload stream from device after command get_breathing_rate
      message:
        name: get_breathing_rate_Response_Message
        title: get_breathing_rate Response
        payload:
          $ref: '#/components/schemas/get_breathing_rate_Response'
        x-omniuart:
          kind: response
          command: get_breathing_rate
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_presence_sensitivity:
    publish:
      summary: 'Send command get_presence_sensitivity (ID: 0x10)'
      description: Higher finds smaller movements
      message:
        name: get_presence_sensitivity_Message
        title: get_presence_sensitivity Command
        description: Higher finds smaller movements
        payload:
          $ref: '#/components/schemas/get_presence_sensitivity_Request'
        x-omniuart:
          kind: command
          name: get_presence_sensitivity
          id: 16
          safety: read_only
          tags:
          - Presence
  omniuart/resp/get_presence_sensitivity:
    subscribe:
      summary: Receive response for get_presence_sensitivity
      description: Decoded async payload stream from device after command get_presence_sensitivity
      message:
        name: get_presence_sensitivity_Response_Message
        title: get_presence_sensitivity Response
        payload:
          $ref: '#/components/schemas/get_presence_sensitivity_Response'
        x-omniuart:
          kind: response
          command: get_presence_sensitivity
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_presence_sensitivity:
    publish:
      summary: 'Send command set_presence_sensitivity (ID: 0x20)'
      description: Higher finds smaller movements
      message:
        name: set_presence_sensitivity_Message
        title: set_presence_sensitivity Command
        description: Higher finds smaller movements
        payload:
          $ref: '#/components/schemas/set_presence_sensitivity_Request'
        x-omniuart:
          kind: command
          name: set_presence_sensitivity
          id: 32
          safety: idempotent
          tags:
          - Presence
  omniuart/resp/set_presence_sensitivity:
    subscribe:
      summary: Receive response for set_presence_sensitivity
      description: Decoded async payload stream from device after command set_presence_sensitivity
      message:
        name: set_presence_sensitivity_Response_Message
        title: set_presence_sensitivity Response
        payload:
          $ref: '#/components/schemas/set_presence_sensitivity_Response'
        x-omniuart:
          kind: response
          command: set_presence_sensitivity
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_detection_range:
    publish:
      summary: 'Send command get_detection_range (ID: 0x10)'
      description: People further away are ignored
      message:
        name: get_detection_range_Message
        title: get_detection_range Command
        description: People further away are ignored
        payload:
          $ref: '#/components/schemas/get_detection_range_Request'
        x-omniuart:
          kind: command
          name: get_detection_range
          id: 16
          safety: read_only
          tags:
          - Presence
  omniuart/resp/get_detection_range:
    subscribe:
      summary: Receive response for get_detection_range
      description: Decoded async payload stream from device after command get_detection_range
      message:
        name: get_detection_range_Response_Message
        title: get_detection_range Response
        payload:
          $ref: '#/components/schemas/get_detection_range_Response'
        x-omniuart:
          kind: response
          command: get_detection_range
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_detection_range:
    publish:
      summary: 'Send command set_detection_range (ID: 0x20)'
      description: People further away are ignored
      message:
        name: set_detection_range_Message
        title: set_detection_range Command
        description: People further away are ignored
        payload:
          $ref: '#/components/schemas/set_detection_range_Request'
        x-omniuart:
          kind: command
          name: set_detection_range
          id: 32
          safety: idempotent
          tags:
          - Presence
  omniuart/resp/set_detection_range:
    subscribe:
      summary: Receive response for set_detection_range
      description: Decoded async payload stream from device after command set_detection_range
      message:
        name: set_detection_range_Response_Message
        title: set_detection_range Response
        payload:
          $ref: '#/components/schemas/set_detection_range_Response'
        x-omniuart:
          kind: response
          command: set_detection_range
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_empty_delay:
    publish:
      summary: 'Send command get_empty_delay (ID: 0x10)'
      description: Time without a person before the room is empty
      message:
        name: get_empty_delay_Message
        title: get_empty_delay Command
        description: Time without a person before the room is empty
        payload:
          $ref: '#/components/schemas/get_empty_delay_Request'
        x-omniuart:
          kind: command
          name: get_empty_delay
          id: 16
          safety: read_only
          tags:
          - Presence
  omniuart/resp/get_empty_delay:
    subscribe:
      summary: Receive response for get_empty_delay
      description: Decoded async payload stream from device after command get_empty_delay
      message:
        name: get_empty_delay_Response_Message
        title: get_empty_delay Response
        payload:
          $ref: '#/components/schemas/get_empty_delay_Response'
        x-omniuart:
          kind: response
          command: get_empty_delay
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_empty_delay:
    publish:
      summary: 'Send command set_empty_delay (ID: 0x20)'
      description: Time without a person before the room is empty
      message:
        name: set_empty_delay_Message
        title: set_empty_delay Command
        description: Time without a person before the room is empty
        payload:
          $ref: '#/components/schemas/set_empty_delay_Request'
        x-omniuart:
          kind: command
          name: set_empty_delay
          id: 32
          safety: idempotent
          tags:
          - Presence
  omniuart/resp/set_empty_delay:
    subscribe:
      summary: Receive response for set_empty_delay
      description: Decoded async payload stream from device after command set_empty_delay
      message:
        name: set_empty_delay_Response_Message
        title: set_empty_delay Response
        payload:
          $ref: '#/components/schemas/set_empty_delay_Response'
        x-omniuart:
          kind: response
          command: set_empty_delay
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_light_level:
    publish:
      summary: 'Send command get_light_level (ID: 0x10)'
      description: Light in the room
      message:
        name: get_light_level_Message
        title: get_light_level Command
        description: Light in the room
        payload:
          $ref: '#/components/schemas/get_light_level_Request'
        x-omniuart:
          kind: command
          name: get_light_level
          id: 16
          safety: read_only
          tags:
          - Light and sound
  omniuart/resp/get_light_level:
    subscribe:
      summary: Receive response for get_light_level
      description: Decoded async payload stream from device after command get_light_level
      message:
        name: get_light_level_Response_Message
        title: get_light_level Response
        payload:
          $ref: '#/components/schemas/get_light_level_Response'
        x-omniuart:
          kind: response
          command: get_light_level
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_colour_temperature:
    publish:
      summary: 'Send command get_colour_temperature (ID: 0x10)'
      description: Colour of the light
      message:
        name: get_colour_temperature_Message
        title: get_colour_temperature Command
        description: Colour of the light
        payload:
          $ref: '#/components/schemas/get_colour_temperature_Request'
        x-omniuart:
          kind: command
          name: get_colour_temperature
          id: 16
          safety: read_only
          tags:
          - Light and sound
  omniuart/resp/get_colour_temperature:
    subscribe:
      summary: Receive response for get_colour_temperature
      description: Decoded async payload stream from device after command get_colour_temperature
      message:
        name: get_colour_temperature_Response_Message
        title: get_colour_temperature Response
        payload:
          $ref: '#/components/schemas/get_colour_temperature_Response'
        x-omniuart:
          kind: response
          command: get_colour_temperature
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_sound_level:
    publish:
      summary: 'Send command get_sound_level (ID: 0x10)'
      description: Sound in the room. No sound is recorded.
      message:
        name: get_sound_level_Message
        title: get_sound_level Command
        description: Sound in the room. No sound is recorded.
        payload:
          $ref: '#/components/schemas/get_sound_level_Request'
        x-omniuart:
          kind: command
          name: get_sound_level
          id: 16
          safety: read_only
          tags:
          - Light and sound
  omniuart/resp/get_sound_level:
    subscribe:
      summary: Receive response for get_sound_level
      description: Decoded async payload stream from device after command get_sound_level
      message:
        name: get_sound_level_Response_Message
        title: get_sound_level Response
        payload:
          $ref: '#/components/schemas/get_sound_level_Response'
        x-omniuart:
          kind: response
          command: get_sound_level
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_status_light:
    publish:
      summary: 'Send command get_status_light (ID: 0x10)'
      description: The light on the front
      message:
        name: get_status_light_Message
        title: get_status_light Command
        description: The light on the front
        payload:
          $ref: '#/components/schemas/get_status_light_Request'
        x-omniuart:
          kind: command
          name: get_status_light
          id: 16
          safety: read_only
          tags:
          - Light and sound
  omniuart/resp/get_status_light:
    subscribe:
      summary: Receive response for get_status_light
      description: Decoded async payload stream from device after command get_status_light
      message:
        name: get_status_light_Response_Message
        title: get_status_light Response
        payload:
          $ref: '#/components/schemas/get_status_light_Response'
        x-omniuart:
          kind: response
          command: get_status_light
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_status_light:
    publish:
      summary: 'Send command set_status_light (ID: 0x20)'
      description: The light on the front
      message:
        name: set_status_light_Message
        title: set_status_light Command
        description: The light on the front
        payload:
          $ref: '#/components/schemas/set_status_light_Request'
        x-omniuart:
          kind: command
          name: set_status_light
          id: 32
          safety: idempotent
          tags:
          - Light and sound
  omniuart/resp/set_status_light:
    subscribe:
      summary: Receive response for set_status_light
      description: Decoded async payload stream from device after command set_status_light
      message:
        name: set_status_light_Response_Message
        title: set_status_light Response
        payload:
          $ref: '#/components/schemas/set_status_light_Response'
        x-omniuart:
          kind: response
          command: set_status_light
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_status_light_colour:
    publish:
      summary: 'Send command get_status_light_colour (ID: 0x10)'
      description: Red, green and blue
      message:
        name: get_status_light_colour_Message
        title: get_status_light_colour Command
        description: Red, green and blue
        payload:
          $ref: '#/components/schemas/get_status_light_colour_Request'
        x-omniuart:
          kind: command
          name: get_status_light_colour
          id: 16
          safety: read_only
          tags:
          - Light and sound
  omniuart/resp/get_status_light_colour:
    subscribe:
      summary: Receive response for get_status_light_colour
      description: Decoded async payload stream from device after command get_status_light_colour
      message:
        name: get_status_light_colour_Response_Message
        title: get_status_light_colour Response
        payload:
          $ref: '#/components/schemas/get_status_light_colour_Response'
        x-omniuart:
          kind: response
          command: get_status_light_colour
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_status_light_colour:
    publish:
      summary: 'Send command set_status_light_colour (ID: 0x20)'
      description: Red, green and blue
      message:
        name: set_status_light_colour_Message
        title: set_status_light_colour Command
        description: Red, green and blue
        payload:
          $ref: '#/components/schemas/set_status_light_colour_Request'
        x-omniuart:
          kind: command
          name: set_status_light_colour
          id: 32
          safety: idempotent
          tags:
          - Light and sound
  omniuart/resp/set_status_light_colour:
    subscribe:
      summary: Receive response for set_status_light_colour
      description: Decoded async payload stream from device after command set_status_light_colour
      message:
        name: set_status_light_colour_Response_Message
        title: set_status_light_colour Response
        payload:
          $ref: '#/components/schemas/set_status_light_colour_Response'
        x-omniuart:
          kind: response
          command: set_status_light_colour
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_clock:
    publish:
      summary: 'Send command get_clock (ID: 0x10)'
      description: The sensor's clock
      message:
        name: get_clock_Message
        title: get_clock Command
        description: The sensor's clock
        payload:
          $ref: '#/components/schemas/get_clock_Request'
        x-omniuart:
          kind: command
          name: get_clock
          id: 16
          safety: read_only
          tags:
          - Time
          - ui:clock
  omniuart/resp/get_clock:
    subscribe:
      summary: Receive response for get_clock
      description: Decoded async payload stream from device after command get_clock
      message:
        name: get_clock_Response_Message
        title: get_clock Response
        payload:
          $ref: '#/components/schemas/get_clock_Response'
        x-omniuart:
          kind: response
          command: get_clock
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_clock:
    publish:
      summary: 'Send command set_clock (ID: 0x20)'
      description: The sensor's clock
      message:
        name: set_clock_Message
        title: set_clock Command
        description: The sensor's clock
        payload:
          $ref: '#/components/schemas/set_clock_Request'
        x-omniuart:
          kind: command
          name: set_clock
          id: 32
          safety: idempotent
          tags:
          - Time
          - ui:clock
  omniuart/resp/set_clock:
    subscribe:
      summary: Receive response for set_clock
      description: Decoded async payload stream from device after command set_clock
      message:
        name: set_clock_Response_Message
        title: set_clock Response
        payload:
          $ref: '#/components/schemas/set_clock_Response'
        x-omniuart:
          kind: response
          command: set_clock
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_time_zone_hours:
    publish:
      summary: 'Send command get_time_zone_hours (ID: 0x10)'
      description: Hours from UTC
      message:
        name: get_time_zone_hours_Message
        title: get_time_zone_hours Command
        description: Hours from UTC
        payload:
          $ref: '#/components/schemas/get_time_zone_hours_Request'
        x-omniuart:
          kind: command
          name: get_time_zone_hours
          id: 16
          safety: read_only
          tags:
          - Time
          - ui:utc-offset-hours
  omniuart/resp/get_time_zone_hours:
    subscribe:
      summary: Receive response for get_time_zone_hours
      description: Decoded async payload stream from device after command get_time_zone_hours
      message:
        name: get_time_zone_hours_Response_Message
        title: get_time_zone_hours Response
        payload:
          $ref: '#/components/schemas/get_time_zone_hours_Response'
        x-omniuart:
          kind: response
          command: get_time_zone_hours
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_time_zone_hours:
    publish:
      summary: 'Send command set_time_zone_hours (ID: 0x20)'
      description: Hours from UTC
      message:
        name: set_time_zone_hours_Message
        title: set_time_zone_hours Command
        description: Hours from UTC
        payload:
          $ref: '#/components/schemas/set_time_zone_hours_Request'
        x-omniuart:
          kind: command
          name: set_time_zone_hours
          id: 32
          safety: idempotent
          tags:
          - Time
  omniuart/resp/set_time_zone_hours:
    subscribe:
      summary: Receive response for set_time_zone_hours
      description: Decoded async payload stream from device after command set_time_zone_hours
      message:
        name: set_time_zone_hours_Response_Message
        title: set_time_zone_hours Response
        payload:
          $ref: '#/components/schemas/set_time_zone_hours_Response'
        x-omniuart:
          kind: response
          command: set_time_zone_hours
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_time_zone_minutes:
    publish:
      summary: 'Send command get_time_zone_minutes (ID: 0x10)'
      description: Minutes added to the hours
      message:
        name: get_time_zone_minutes_Message
        title: get_time_zone_minutes Command
        description: Minutes added to the hours
        payload:
          $ref: '#/components/schemas/get_time_zone_minutes_Request'
        x-omniuart:
          kind: command
          name: get_time_zone_minutes
          id: 16
          safety: read_only
          tags:
          - Time
          - ui:utc-offset-minutes
  omniuart/resp/get_time_zone_minutes:
    subscribe:
      summary: Receive response for get_time_zone_minutes
      description: Decoded async payload stream from device after command get_time_zone_minutes
      message:
        name: get_time_zone_minutes_Response_Message
        title: get_time_zone_minutes Response
        payload:
          $ref: '#/components/schemas/get_time_zone_minutes_Response'
        x-omniuart:
          kind: response
          command: get_time_zone_minutes
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_time_zone_minutes:
    publish:
      summary: 'Send command set_time_zone_minutes (ID: 0x20)'
      description: Minutes added to the hours
      message:
        name: set_time_zone_minutes_Message
        title: set_time_zone_minutes Command
        description: Minutes added to the hours
        payload:
          $ref: '#/components/schemas/set_time_zone_minutes_Request'
        x-omniuart:
          kind: command
          name: set_time_zone_minutes
          id: 32
          safety: idempotent
          tags:
          - Time
  omniuart/resp/set_time_zone_minutes:
    subscribe:
      summary: Receive response for set_time_zone_minutes
      description: Decoded async payload stream from device after command set_time_zone_minutes
      message:
        name: set_time_zone_minutes_Response_Message
        title: set_time_zone_minutes Response
        payload:
          $ref: '#/components/schemas/set_time_zone_minutes_Response'
        x-omniuart:
          kind: response
          command: set_time_zone_minutes
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_uptime:
    publish:
      summary: 'Send command get_uptime (ID: 0x10)'
      description: Since the last restart
      message:
        name: get_uptime_Message
        title: get_uptime Command
        description: Since the last restart
        payload:
          $ref: '#/components/schemas/get_uptime_Request'
        x-omniuart:
          kind: command
          name: get_uptime
          id: 16
          safety: read_only
          tags:
          - Time
  omniuart/resp/get_uptime:
    subscribe:
      summary: Receive response for get_uptime
      description: Decoded async payload stream from device after command get_uptime
      message:
        name: get_uptime_Response_Message
        title: get_uptime Response
        payload:
          $ref: '#/components/schemas/get_uptime_Response'
        x-omniuart:
          kind: response
          command: get_uptime
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_display_brightness:
    publish:
      summary: 'Send command get_display_brightness (ID: 0x10)'
      description: Backlight
      message:
        name: get_display_brightness_Message
        title: get_display_brightness Command
        description: Backlight
        payload:
          $ref: '#/components/schemas/get_display_brightness_Request'
        x-omniuart:
          kind: command
          name: get_display_brightness
          id: 16
          safety: read_only
          tags:
          - Display
  omniuart/resp/get_display_brightness:
    subscribe:
      summary: Receive response for get_display_brightness
      description: Decoded async payload stream from device after command get_display_brightness
      message:
        name: get_display_brightness_Response_Message
        title: get_display_brightness Response
        payload:
          $ref: '#/components/schemas/get_display_brightness_Response'
        x-omniuart:
          kind: response
          command: get_display_brightness
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_display_brightness:
    publish:
      summary: 'Send command set_display_brightness (ID: 0x20)'
      description: Backlight
      message:
        name: set_display_brightness_Message
        title: set_display_brightness Command
        description: Backlight
        payload:
          $ref: '#/components/schemas/set_display_brightness_Request'
        x-omniuart:
          kind: command
          name: set_display_brightness
          id: 32
          safety: idempotent
          tags:
          - Display
  omniuart/resp/set_display_brightness:
    subscribe:
      summary: Receive response for set_display_brightness
      description: Decoded async payload stream from device after command set_display_brightness
      message:
        name: set_display_brightness_Response_Message
        title: set_display_brightness Response
        payload:
          $ref: '#/components/schemas/set_display_brightness_Response'
        x-omniuart:
          kind: response
          command: set_display_brightness
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_temperature_unit:
    publish:
      summary: 'Send command get_temperature_unit (ID: 0x10)'
      description: On the sensor's own display
      message:
        name: get_temperature_unit_Message
        title: get_temperature_unit Command
        description: On the sensor's own display
        payload:
          $ref: '#/components/schemas/get_temperature_unit_Request'
        x-omniuart:
          kind: command
          name: get_temperature_unit
          id: 16
          safety: read_only
          tags:
          - Display
  omniuart/resp/get_temperature_unit:
    subscribe:
      summary: Receive response for get_temperature_unit
      description: Decoded async payload stream from device after command get_temperature_unit
      message:
        name: get_temperature_unit_Response_Message
        title: get_temperature_unit Response
        payload:
          $ref: '#/components/schemas/get_temperature_unit_Response'
        x-omniuart:
          kind: response
          command: get_temperature_unit
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_temperature_unit:
    publish:
      summary: 'Send command set_temperature_unit (ID: 0x20)'
      description: On the sensor's own display
      message:
        name: set_temperature_unit_Message
        title: set_temperature_unit Command
        description: On the sensor's own display
        payload:
          $ref: '#/components/schemas/set_temperature_unit_Request'
        x-omniuart:
          kind: command
          name: set_temperature_unit
          id: 32
          safety: idempotent
          tags:
          - Display
  omniuart/resp/set_temperature_unit:
    subscribe:
      summary: Receive response for set_temperature_unit
      description: Decoded async payload stream from device after command set_temperature_unit
      message:
        name: set_temperature_unit_Response_Message
        title: set_temperature_unit Response
        payload:
          $ref: '#/components/schemas/set_temperature_unit_Response'
        x-omniuart:
          kind: response
          command: set_temperature_unit
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_display_text:
    publish:
      summary: 'Send command get_display_text (ID: 0x10)'
      description: What the display shows now
      message:
        name: get_display_text_Message
        title: get_display_text Command
        description: What the display shows now
        payload:
          $ref: '#/components/schemas/get_display_text_Request'
        x-omniuart:
          kind: command
          name: get_display_text
          id: 16
          safety: read_only
          tags:
          - Display
          - ui:lcd
  omniuart/resp/get_display_text:
    subscribe:
      summary: Receive response for get_display_text
      description: Decoded async payload stream from device after command get_display_text
      message:
        name: get_display_text_Response_Message
        title: get_display_text Response
        payload:
          $ref: '#/components/schemas/get_display_text_Response'
        x-omniuart:
          kind: response
          command: get_display_text
          timeout_ms: 500
          id: 144
  omniuart/cmd/press_button:
    publish:
      summary: 'Send command press_button (ID: 0x20)'
      description: 'The same as a press of the button on the sensor. A: next page,
        long: change the unit. B: page before, long: silence the alarm.'
      message:
        name: press_button_Message
        title: press_button Command
        description: 'The same as a press of the button on the sensor. A: next page,
          long: change the unit. B: page before, long: silence the alarm.'
        payload:
          $ref: '#/components/schemas/press_button_Request'
        x-omniuart:
          kind: command
          name: press_button
          id: 32
          safety: idempotent
          tags:
          - Display
          - ui:button
  omniuart/resp/press_button:
    subscribe:
      summary: Receive response for press_button
      description: Decoded async payload stream from device after command press_button
      message:
        name: press_button_Response_Message
        title: press_button Response
        payload:
          $ref: '#/components/schemas/press_button_Response'
        x-omniuart:
          kind: response
          command: press_button
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_alarm_state:
    publish:
      summary: 'Send command get_alarm_state (ID: 0x10)'
      description: The alarm that is active
      message:
        name: get_alarm_state_Message
        title: get_alarm_state Command
        description: The alarm that is active
        payload:
          $ref: '#/components/schemas/get_alarm_state_Request'
        x-omniuart:
          kind: command
          name: get_alarm_state
          id: 16
          safety: read_only
          tags:
          - Alarms
  omniuart/resp/get_alarm_state:
    subscribe:
      summary: Receive response for get_alarm_state
      description: Decoded async payload stream from device after command get_alarm_state
      message:
        name: get_alarm_state_Response_Message
        title: get_alarm_state Response
        payload:
          $ref: '#/components/schemas/get_alarm_state_Response'
        x-omniuart:
          kind: response
          command: get_alarm_state
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_temperature_alarm_limit:
    publish:
      summary: 'Send command get_temperature_alarm_limit (ID: 0x10)'
      description: The alarm starts at this temperature
      message:
        name: get_temperature_alarm_limit_Message
        title: get_temperature_alarm_limit Command
        description: The alarm starts at this temperature
        payload:
          $ref: '#/components/schemas/get_temperature_alarm_limit_Request'
        x-omniuart:
          kind: command
          name: get_temperature_alarm_limit
          id: 16
          safety: read_only
          tags:
          - Alarms
  omniuart/resp/get_temperature_alarm_limit:
    subscribe:
      summary: Receive response for get_temperature_alarm_limit
      description: Decoded async payload stream from device after command get_temperature_alarm_limit
      message:
        name: get_temperature_alarm_limit_Response_Message
        title: get_temperature_alarm_limit Response
        payload:
          $ref: '#/components/schemas/get_temperature_alarm_limit_Response'
        x-omniuart:
          kind: response
          command: get_temperature_alarm_limit
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_temperature_alarm_limit:
    publish:
      summary: 'Send command set_temperature_alarm_limit (ID: 0x20)'
      description: The alarm starts at this temperature
      message:
        name: set_temperature_alarm_limit_Message
        title: set_temperature_alarm_limit Command
        description: The alarm starts at this temperature
        payload:
          $ref: '#/components/schemas/set_temperature_alarm_limit_Request'
        x-omniuart:
          kind: command
          name: set_temperature_alarm_limit
          id: 32
          safety: idempotent
          tags:
          - Alarms
  omniuart/resp/set_temperature_alarm_limit:
    subscribe:
      summary: Receive response for set_temperature_alarm_limit
      description: Decoded async payload stream from device after command set_temperature_alarm_limit
      message:
        name: set_temperature_alarm_limit_Response_Message
        title: set_temperature_alarm_limit Response
        payload:
          $ref: '#/components/schemas/set_temperature_alarm_limit_Response'
        x-omniuart:
          kind: response
          command: set_temperature_alarm_limit
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_alarm_sound:
    publish:
      summary: 'Send command get_alarm_sound (ID: 0x10)'
      description: Sound the buzzer in an alarm
      message:
        name: get_alarm_sound_Message
        title: get_alarm_sound Command
        description: Sound the buzzer in an alarm
        payload:
          $ref: '#/components/schemas/get_alarm_sound_Request'
        x-omniuart:
          kind: command
          name: get_alarm_sound
          id: 16
          safety: read_only
          tags:
          - Alarms
  omniuart/resp/get_alarm_sound:
    subscribe:
      summary: Receive response for get_alarm_sound
      description: Decoded async payload stream from device after command get_alarm_sound
      message:
        name: get_alarm_sound_Response_Message
        title: get_alarm_sound Response
        payload:
          $ref: '#/components/schemas/get_alarm_sound_Response'
        x-omniuart:
          kind: response
          command: get_alarm_sound
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_alarm_sound:
    publish:
      summary: 'Send command set_alarm_sound (ID: 0x20)'
      description: Sound the buzzer in an alarm
      message:
        name: set_alarm_sound_Message
        title: set_alarm_sound Command
        description: Sound the buzzer in an alarm
        payload:
          $ref: '#/components/schemas/set_alarm_sound_Request'
        x-omniuart:
          kind: command
          name: set_alarm_sound
          id: 32
          safety: idempotent
          tags:
          - Alarms
  omniuart/resp/set_alarm_sound:
    subscribe:
      summary: Receive response for set_alarm_sound
      description: Decoded async payload stream from device after command set_alarm_sound
      message:
        name: set_alarm_sound_Response_Message
        title: set_alarm_sound Response
        payload:
          $ref: '#/components/schemas/set_alarm_sound_Response'
        x-omniuart:
          kind: response
          command: set_alarm_sound
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_alarm_volume:
    publish:
      summary: 'Send command get_alarm_volume (ID: 0x10)'
      description: Buzzer volume
      message:
        name: get_alarm_volume_Message
        title: get_alarm_volume Command
        description: Buzzer volume
        payload:
          $ref: '#/components/schemas/get_alarm_volume_Request'
        x-omniuart:
          kind: command
          name: get_alarm_volume
          id: 16
          safety: read_only
          tags:
          - Alarms
  omniuart/resp/get_alarm_volume:
    subscribe:
      summary: Receive response for get_alarm_volume
      description: Decoded async payload stream from device after command get_alarm_volume
      message:
        name: get_alarm_volume_Response_Message
        title: get_alarm_volume Response
        payload:
          $ref: '#/components/schemas/get_alarm_volume_Response'
        x-omniuart:
          kind: response
          command: get_alarm_volume
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_alarm_volume:
    publish:
      summary: 'Send command set_alarm_volume (ID: 0x20)'
      description: Buzzer volume
      message:
        name: set_alarm_volume_Message
        title: set_alarm_volume Command
        description: Buzzer volume
        payload:
          $ref: '#/components/schemas/set_alarm_volume_Request'
        x-omniuart:
          kind: command
          name: set_alarm_volume
          id: 32
          safety: idempotent
          tags:
          - Alarms
  omniuart/resp/set_alarm_volume:
    subscribe:
      summary: Receive response for set_alarm_volume
      description: Decoded async payload stream from device after command set_alarm_volume
      message:
        name: set_alarm_volume_Response_Message
        title: set_alarm_volume Response
        payload:
          $ref: '#/components/schemas/set_alarm_volume_Response'
        x-omniuart:
          kind: response
          command: set_alarm_volume
          timeout_ms: 500
          id: 160
  omniuart/cmd/test_buzzer:
    publish:
      summary: 'Send command test_buzzer (ID: 0x20)'
      description: Sound the buzzer for one second
      message:
        name: test_buzzer_Message
        title: test_buzzer Command
        description: Sound the buzzer for one second
        payload:
          $ref: '#/components/schemas/test_buzzer_Request'
        x-omniuart:
          kind: command
          name: test_buzzer
          id: 32
          safety: mutating
          safety_reason: The buzzer is loud.
          tags:
          - Alarms
  omniuart/resp/test_buzzer:
    subscribe:
      summary: Receive response for test_buzzer
      description: Decoded async payload stream from device after command test_buzzer
      message:
        name: test_buzzer_Response_Message
        title: test_buzzer Response
        payload:
          $ref: '#/components/schemas/test_buzzer_Response'
        x-omniuart:
          kind: response
          command: test_buzzer
          timeout_ms: 3000
          id: 160
  omniuart/cmd/get_battery_level:
    publish:
      summary: 'Send command get_battery_level (ID: 0x10)'
      description: Charge that is left
      message:
        name: get_battery_level_Message
        title: get_battery_level Command
        description: Charge that is left
        payload:
          $ref: '#/components/schemas/get_battery_level_Request'
        x-omniuart:
          kind: command
          name: get_battery_level
          id: 16
          safety: read_only
          tags:
          - Power
  omniuart/resp/get_battery_level:
    subscribe:
      summary: Receive response for get_battery_level
      description: Decoded async payload stream from device after command get_battery_level
      message:
        name: get_battery_level_Response_Message
        title: get_battery_level Response
        payload:
          $ref: '#/components/schemas/get_battery_level_Response'
        x-omniuart:
          kind: response
          command: get_battery_level
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_battery_voltage:
    publish:
      summary: 'Send command get_battery_voltage (ID: 0x10)'
      description: Battery voltage
      message:
        name: get_battery_voltage_Message
        title: get_battery_voltage Command
        description: Battery voltage
        payload:
          $ref: '#/components/schemas/get_battery_voltage_Request'
        x-omniuart:
          kind: command
          name: get_battery_voltage
          id: 16
          safety: read_only
          tags:
          - Power
  omniuart/resp/get_battery_voltage:
    subscribe:
      summary: Receive response for get_battery_voltage
      description: Decoded async payload stream from device after command get_battery_voltage
      message:
        name: get_battery_voltage_Response_Message
        title: get_battery_voltage Response
        payload:
          $ref: '#/components/schemas/get_battery_voltage_Response'
        x-omniuart:
          kind: response
          command: get_battery_voltage
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_power_source:
    publish:
      summary: 'Send command get_power_source (ID: 0x10)'
      description: What powers the sensor now
      message:
        name: get_power_source_Message
        title: get_power_source Command
        description: What powers the sensor now
        payload:
          $ref: '#/components/schemas/get_power_source_Request'
        x-omniuart:
          kind: command
          name: get_power_source
          id: 16
          safety: read_only
          tags:
          - Power
  omniuart/resp/get_power_source:
    subscribe:
      summary: Receive response for get_power_source
      description: Decoded async payload stream from device after command get_power_source
      message:
        name: get_power_source_Response_Message
        title: get_power_source Response
        payload:
          $ref: '#/components/schemas/get_power_source_Response'
        x-omniuart:
          kind: response
          command: get_power_source
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_low_power_mode:
    publish:
      summary: 'Send command get_low_power_mode (ID: 0x10)'
      description: Measure less often to save the battery
      message:
        name: get_low_power_mode_Message
        title: get_low_power_mode Command
        description: Measure less often to save the battery
        payload:
          $ref: '#/components/schemas/get_low_power_mode_Request'
        x-omniuart:
          kind: command
          name: get_low_power_mode
          id: 16
          safety: read_only
          tags:
          - Power
  omniuart/resp/get_low_power_mode:
    subscribe:
      summary: Receive response for get_low_power_mode
      description: Decoded async payload stream from device after command get_low_power_mode
      message:
        name: get_low_power_mode_Response_Message
        title: get_low_power_mode Response
        payload:
          $ref: '#/components/schemas/get_low_power_mode_Response'
        x-omniuart:
          kind: response
          command: get_low_power_mode
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_low_power_mode:
    publish:
      summary: 'Send command set_low_power_mode (ID: 0x20)'
      description: Measure less often to save the battery
      message:
        name: set_low_power_mode_Message
        title: set_low_power_mode Command
        description: Measure less often to save the battery
        payload:
          $ref: '#/components/schemas/set_low_power_mode_Request'
        x-omniuart:
          kind: command
          name: set_low_power_mode
          id: 32
          safety: idempotent
          tags:
          - Power
  omniuart/resp/set_low_power_mode:
    subscribe:
      summary: Receive response for set_low_power_mode
      description: Decoded async payload stream from device after command set_low_power_mode
      message:
        name: set_low_power_mode_Response_Message
        title: set_low_power_mode Response
        payload:
          $ref: '#/components/schemas/set_low_power_mode_Response'
        x-omniuart:
          kind: response
          command: set_low_power_mode
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_measurement_interval:
    publish:
      summary: 'Send command get_measurement_interval (ID: 0x10)'
      description: Time between measurements
      message:
        name: get_measurement_interval_Message
        title: get_measurement_interval Command
        description: Time between measurements
        payload:
          $ref: '#/components/schemas/get_measurement_interval_Request'
        x-omniuart:
          kind: command
          name: get_measurement_interval
          id: 16
          safety: read_only
          tags:
          - Power
  omniuart/resp/get_measurement_interval:
    subscribe:
      summary: Receive response for get_measurement_interval
      description: Decoded async payload stream from device after command get_measurement_interval
      message:
        name: get_measurement_interval_Response_Message
        title: get_measurement_interval Response
        payload:
          $ref: '#/components/schemas/get_measurement_interval_Response'
        x-omniuart:
          kind: response
          command: get_measurement_interval
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_measurement_interval:
    publish:
      summary: 'Send command set_measurement_interval (ID: 0x20)'
      description: Time between measurements
      message:
        name: set_measurement_interval_Message
        title: set_measurement_interval Command
        description: Time between measurements
        payload:
          $ref: '#/components/schemas/set_measurement_interval_Request'
        x-omniuart:
          kind: command
          name: set_measurement_interval
          id: 32
          safety: idempotent
          tags:
          - Power
  omniuart/resp/set_measurement_interval:
    subscribe:
      summary: Receive response for set_measurement_interval
      description: Decoded async payload stream from device after command set_measurement_interval
      message:
        name: set_measurement_interval_Response_Message
        title: set_measurement_interval Response
        payload:
          $ref: '#/components/schemas/set_measurement_interval_Response'
        x-omniuart:
          kind: response
          command: set_measurement_interval
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_wifi_name:
    publish:
      summary: 'Send command get_wifi_name (ID: 0x10)'
      description: Wi-Fi network
      message:
        name: get_wifi_name_Message
        title: get_wifi_name Command
        description: Wi-Fi network
        payload:
          $ref: '#/components/schemas/get_wifi_name_Request'
        x-omniuart:
          kind: command
          name: get_wifi_name
          id: 16
          safety: read_only
          tags:
          - Network
  omniuart/resp/get_wifi_name:
    subscribe:
      summary: Receive response for get_wifi_name
      description: Decoded async payload stream from device after command get_wifi_name
      message:
        name: get_wifi_name_Response_Message
        title: get_wifi_name Response
        payload:
          $ref: '#/components/schemas/get_wifi_name_Response'
        x-omniuart:
          kind: response
          command: get_wifi_name
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_wifi_name:
    publish:
      summary: 'Send command set_wifi_name (ID: 0x20)'
      description: Wi-Fi network
      message:
        name: set_wifi_name_Message
        title: set_wifi_name Command
        description: Wi-Fi network
        payload:
          $ref: '#/components/schemas/set_wifi_name_Request'
        x-omniuart:
          kind: command
          name: set_wifi_name
          id: 32
          safety: idempotent
          tags:
          - Network
  omniuart/resp/set_wifi_name:
    subscribe:
      summary: Receive response for set_wifi_name
      description: Decoded async payload stream from device after command set_wifi_name
      message:
        name: set_wifi_name_Response_Message
        title: set_wifi_name Response
        payload:
          $ref: '#/components/schemas/set_wifi_name_Response'
        x-omniuart:
          kind: response
          command: set_wifi_name
          timeout_ms: 500
          id: 160
  omniuart/cmd/set_wifi_password:
    publish:
      summary: 'Send command set_wifi_password (ID: 0x20)'
      description: Can be written, but never read back
      message:
        name: set_wifi_password_Message
        title: set_wifi_password Command
        description: Can be written, but never read back
        payload:
          $ref: '#/components/schemas/set_wifi_password_Request'
        x-omniuart:
          kind: command
          name: set_wifi_password
          id: 32
          safety: idempotent
          tags:
          - Network
  omniuart/resp/set_wifi_password:
    subscribe:
      summary: Receive response for set_wifi_password
      description: Decoded async payload stream from device after command set_wifi_password
      message:
        name: set_wifi_password_Response_Message
        title: set_wifi_password Response
        payload:
          $ref: '#/components/schemas/set_wifi_password_Response'
        x-omniuart:
          kind: response
          command: set_wifi_password
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_signal_strength:
    publish:
      summary: 'Send command get_signal_strength (ID: 0x10)'
      description: Wi-Fi signal
      message:
        name: get_signal_strength_Message
        title: get_signal_strength Command
        description: Wi-Fi signal
        payload:
          $ref: '#/components/schemas/get_signal_strength_Request'
        x-omniuart:
          kind: command
          name: get_signal_strength
          id: 16
          safety: read_only
          tags:
          - Network
  omniuart/resp/get_signal_strength:
    subscribe:
      summary: Receive response for get_signal_strength
      description: Decoded async payload stream from device after command get_signal_strength
      message:
        name: get_signal_strength_Response_Message
        title: get_signal_strength Response
        payload:
          $ref: '#/components/schemas/get_signal_strength_Response'
        x-omniuart:
          kind: response
          command: get_signal_strength
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_ip_address:
    publish:
      summary: 'Send command get_ip_address (ID: 0x10)'
      description: Given by the network
      message:
        name: get_ip_address_Message
        title: get_ip_address Command
        description: Given by the network
        payload:
          $ref: '#/components/schemas/get_ip_address_Request'
        x-omniuart:
          kind: command
          name: get_ip_address
          id: 16
          safety: read_only
          tags:
          - Network
  omniuart/resp/get_ip_address:
    subscribe:
      summary: Receive response for get_ip_address
      description: Decoded async payload stream from device after command get_ip_address
      message:
        name: get_ip_address_Response_Message
        title: get_ip_address Response
        payload:
          $ref: '#/components/schemas/get_ip_address_Response'
        x-omniuart:
          kind: response
          command: get_ip_address
          timeout_ms: 500
          id: 144
  omniuart/cmd/get_server_address:
    publish:
      summary: 'Send command get_server_address (ID: 0x10)'
      description: Where the readings go
      message:
        name: get_server_address_Message
        title: get_server_address Command
        description: Where the readings go
        payload:
          $ref: '#/components/schemas/get_server_address_Request'
        x-omniuart:
          kind: command
          name: get_server_address
          id: 16
          safety: read_only
          tags:
          - Network
  omniuart/resp/get_server_address:
    subscribe:
      summary: Receive response for get_server_address
      description: Decoded async payload stream from device after command get_server_address
      message:
        name: get_server_address_Response_Message
        title: get_server_address Response
        payload:
          $ref: '#/components/schemas/get_server_address_Response'
        x-omniuart:
          kind: response
          command: get_server_address
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_server_address:
    publish:
      summary: 'Send command set_server_address (ID: 0x20)'
      description: Where the readings go
      message:
        name: set_server_address_Message
        title: set_server_address Command
        description: Where the readings go
        payload:
          $ref: '#/components/schemas/set_server_address_Request'
        x-omniuart:
          kind: command
          name: set_server_address
          id: 32
          safety: idempotent
          tags:
          - Network
  omniuart/resp/set_server_address:
    subscribe:
      summary: Receive response for set_server_address
      description: Decoded async payload stream from device after command set_server_address
      message:
        name: set_server_address_Response_Message
        title: set_server_address Response
        payload:
          $ref: '#/components/schemas/set_server_address_Response'
        x-omniuart:
          kind: response
          command: set_server_address
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_automatic_reports:
    publish:
      summary: 'Send command get_automatic_reports (ID: 0x10)'
      description: Send an air_report message by itself, at most every 5 seconds
      message:
        name: get_automatic_reports_Message
        title: get_automatic_reports Command
        description: Send an air_report message by itself, at most every 5 seconds
        payload:
          $ref: '#/components/schemas/get_automatic_reports_Request'
        x-omniuart:
          kind: command
          name: get_automatic_reports
          id: 16
          safety: read_only
          tags:
          - Network
  omniuart/resp/get_automatic_reports:
    subscribe:
      summary: Receive response for get_automatic_reports
      description: Decoded async payload stream from device after command get_automatic_reports
      message:
        name: get_automatic_reports_Response_Message
        title: get_automatic_reports Response
        payload:
          $ref: '#/components/schemas/get_automatic_reports_Response'
        x-omniuart:
          kind: response
          command: get_automatic_reports
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_automatic_reports:
    publish:
      summary: 'Send command set_automatic_reports (ID: 0x20)'
      description: Send an air_report message by itself, at most every 5 seconds
      message:
        name: set_automatic_reports_Message
        title: set_automatic_reports Command
        description: Send an air_report message by itself, at most every 5 seconds
        payload:
          $ref: '#/components/schemas/set_automatic_reports_Request'
        x-omniuart:
          kind: command
          name: set_automatic_reports
          id: 32
          safety: idempotent
          tags:
          - Network
  omniuart/resp/set_automatic_reports:
    subscribe:
      summary: Receive response for set_automatic_reports
      description: Decoded async payload stream from device after command set_automatic_reports
      message:
        name: set_automatic_reports_Response_Message
        title: set_automatic_reports Response
        payload:
          $ref: '#/components/schemas/set_automatic_reports_Response'
        x-omniuart:
          kind: response
          command: set_automatic_reports
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_settings_lock:
    publish:
      summary: 'Send command get_settings_lock (ID: 0x10)'
      description: When locked, the sensor refuses every other change
      message:
        name: get_settings_lock_Message
        title: get_settings_lock Command
        description: When locked, the sensor refuses every other change
        payload:
          $ref: '#/components/schemas/get_settings_lock_Request'
        x-omniuart:
          kind: command
          name: get_settings_lock
          id: 16
          safety: read_only
          tags:
          - Security
  omniuart/resp/get_settings_lock:
    subscribe:
      summary: Receive response for get_settings_lock
      description: Decoded async payload stream from device after command get_settings_lock
      message:
        name: get_settings_lock_Response_Message
        title: get_settings_lock Response
        payload:
          $ref: '#/components/schemas/get_settings_lock_Response'
        x-omniuart:
          kind: response
          command: get_settings_lock
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_settings_lock:
    publish:
      summary: 'Send command set_settings_lock (ID: 0x20)'
      description: When locked, the sensor refuses every other change
      message:
        name: set_settings_lock_Message
        title: set_settings_lock Command
        description: When locked, the sensor refuses every other change
        payload:
          $ref: '#/components/schemas/set_settings_lock_Request'
        x-omniuart:
          kind: command
          name: set_settings_lock
          id: 32
          safety: idempotent
          tags:
          - Security
  omniuart/resp/set_settings_lock:
    subscribe:
      summary: Receive response for set_settings_lock
      description: Decoded async payload stream from device after command set_settings_lock
      message:
        name: set_settings_lock_Response_Message
        title: set_settings_lock Response
        payload:
          $ref: '#/components/schemas/set_settings_lock_Response'
        x-omniuart:
          kind: response
          command: set_settings_lock
          timeout_ms: 500
          id: 160
  omniuart/cmd/get_server_certificate:
    publish:
      summary: 'Send command get_server_certificate (ID: 0x10)'
      description: Certificate of the server, in several packets
      message:
        name: get_server_certificate_Message
        title: get_server_certificate Command
        description: Certificate of the server, in several packets
        payload:
          $ref: '#/components/schemas/get_server_certificate_Request'
        x-omniuart:
          kind: command
          name: get_server_certificate
          id: 16
          safety: read_only
          tags:
          - Security
  omniuart/resp/get_server_certificate:
    subscribe:
      summary: Receive response for get_server_certificate
      description: Decoded async payload stream from device after command get_server_certificate
      message:
        name: get_server_certificate_Response_Message
        title: get_server_certificate Response
        payload:
          $ref: '#/components/schemas/get_server_certificate_Response'
        x-omniuart:
          kind: response
          command: get_server_certificate
          timeout_ms: 500
          id: 144
  omniuart/cmd/set_server_certificate:
    publish:
      summary: 'Send command set_server_certificate (ID: 0x20)'
      description: Certificate of the server, in several packets
      message:
        name: set_server_certificate_Message
        title: set_server_certificate Command
        description: Certificate of the server, in several packets
        payload:
          $ref: '#/components/schemas/set_server_certificate_Request'
        x-omniuart:
          kind: command
          name: set_server_certificate
          id: 32
          safety: mutating
          safety_reason: The sensor cannot connect with a wrong certificate.
          tags:
          - Security
  omniuart/resp/set_server_certificate:
    subscribe:
      summary: Receive response for set_server_certificate
      description: Decoded async payload stream from device after command set_server_certificate
      message:
        name: set_server_certificate_Response_Message
        title: set_server_certificate Response
        payload:
          $ref: '#/components/schemas/set_server_certificate_Response'
        x-omniuart:
          kind: response
          command: set_server_certificate
          timeout_ms: 500
          id: 160
  omniuart/cmd/allow_update:
    publish:
      summary: 'Send command allow_update (ID: 0x20)'
      description: 'Step 1: open the update window'
      message:
        name: allow_update_Message
        title: allow_update Command
        description: 'Step 1: open the update window'
        payload:
          $ref: '#/components/schemas/allow_update_Request'
        x-omniuart:
          kind: command
          name: allow_update
          id: 32
          safety: idempotent
          tags:
          - Firmware update
  omniuart/resp/allow_update:
    subscribe:
      summary: Receive response for allow_update
      description: Decoded async payload stream from device after command allow_update
      message:
        name: allow_update_Response_Message
        title: allow_update Response
        payload:
          $ref: '#/components/schemas/allow_update_Response'
        x-omniuart:
          kind: response
          command: allow_update
          timeout_ms: 3000
          id: 160
  omniuart/cmd/erase_update_storage:
    publish:
      summary: 'Send command erase_update_storage (ID: 0x20)'
      description: 'Step 2: make room for the new image'
      message:
        name: erase_update_storage_Message
        title: erase_update_storage Command
        description: 'Step 2: make room for the new image'
        payload:
          $ref: '#/components/schemas/erase_update_storage_Request'
        x-omniuart:
          kind: command
          name: erase_update_storage
          id: 32
          safety: destructive
          safety_reason: Erases an image that was uploaded before.
          tags:
          - Firmware update
  omniuart/resp/erase_update_storage:
    subscribe:
      summary: Receive response for erase_update_storage
      description: Decoded async payload stream from device after command erase_update_storage
      message:
        name: erase_update_storage_Response_Message
        title: erase_update_storage Response
        payload:
          $ref: '#/components/schemas/erase_update_storage_Response'
        x-omniuart:
          kind: response
          command: erase_update_storage
          timeout_ms: 3000
          id: 160
  omniuart/cmd/write_firmware_image:
    publish:
      summary: 'Send command write_firmware_image (ID: 0x20)'
      description: 'Step 3: the new image, in blocks of 256 bytes'
      message:
        name: write_firmware_image_Message
        title: write_firmware_image Command
        description: 'Step 3: the new image, in blocks of 256 bytes'
        payload:
          $ref: '#/components/schemas/write_firmware_image_Request'
        x-omniuart:
          kind: command
          name: write_firmware_image
          id: 32
          safety: mutating
          safety_reason: Writes the update storage.
          tags:
          - Firmware update
  omniuart/resp/write_firmware_image:
    subscribe:
      summary: Receive response for write_firmware_image
      description: Decoded async payload stream from device after command write_firmware_image
      message:
        name: write_firmware_image_Response_Message
        title: write_firmware_image Response
        payload:
          $ref: '#/components/schemas/write_firmware_image_Response'
        x-omniuart:
          kind: response
          command: write_firmware_image
          timeout_ms: 500
          id: 160
  omniuart/cmd/install_firmware:
    publish:
      summary: 'Send command install_firmware (ID: 0x20)'
      description: 'Step 4: start the new image'
      message:
        name: install_firmware_Message
        title: install_firmware Command
        description: 'Step 4: start the new image'
        payload:
          $ref: '#/components/schemas/install_firmware_Request'
        x-omniuart:
          kind: command
          name: install_firmware
          id: 32
          safety: destructive
          safety_reason: The sensor installs the image and restarts.
          tags:
          - Firmware update
          - ui:restarts
  omniuart/resp/install_firmware:
    subscribe:
      summary: Receive response for install_firmware
      description: Decoded async payload stream from device after command install_firmware
      message:
        name: install_firmware_Response_Message
        title: install_firmware Response
        payload:
          $ref: '#/components/schemas/install_firmware_Response'
        x-omniuart:
          kind: response
          command: install_firmware
          timeout_ms: 3000
          id: 160
  omniuart/cmd/get_event_log_size:
    publish:
      summary: 'Send command get_event_log_size (ID: 0x10)'
      description: Also starts the log from the beginning
      message:
        name: get_event_log_size_Message
        title: get_event_log_size Command
        description: Also starts the log from the beginning
        payload:
          $ref: '#/components/schemas/get_event_log_size_Request'
        x-omniuart:
          kind: command
          name: get_event_log_size
          id: 16
          safety: read_only
          tags:
          - Logs
  omniuart/resp/get_event_log_size:
    subscribe:
      summary: Receive response for get_event_log_size
      description: Decoded async payload stream from device after command get_event_log_size
      message:
        name: get_event_log_size_Response_Message
        title: get_event_log_size Response
        payload:
          $ref: '#/components/schemas/get_event_log_size_Response'
        x-omniuart:
          kind: response
          command: get_event_log_size
          timeout_ms: 500
          id: 144
  omniuart/cmd/read_event_log:
    publish:
      summary: 'Send command read_event_log (ID: 0x10)'
      description: The next part of the log
      message:
        name: read_event_log_Message
        title: read_event_log Command
        description: The next part of the log
        payload:
          $ref: '#/components/schemas/read_event_log_Request'
        x-omniuart:
          kind: command
          name: read_event_log
          id: 16
          safety: read_only
          tags:
          - Logs
  omniuart/resp/read_event_log:
    subscribe:
      summary: Receive response for read_event_log
      description: Decoded async payload stream from device after command read_event_log
      message:
        name: read_event_log_Response_Message
        title: read_event_log Response
        payload:
          $ref: '#/components/schemas/read_event_log_Response'
        x-omniuart:
          kind: response
          command: read_event_log
          timeout_ms: 500
          id: 144
  omniuart/cmd/clear_event_log:
    publish:
      summary: 'Send command clear_event_log (ID: 0x20)'
      description: Erase the log
      message:
        name: clear_event_log_Message
        title: clear_event_log Command
        description: Erase the log
        payload:
          $ref: '#/components/schemas/clear_event_log_Request'
        x-omniuart:
          kind: command
          name: clear_event_log
          id: 32
          safety: destructive
          safety_reason: The log cannot be recovered.
          tags:
          - Logs
  omniuart/resp/clear_event_log:
    subscribe:
      summary: Receive response for clear_event_log
      description: Decoded async payload stream from device after command clear_event_log
      message:
        name: clear_event_log_Response_Message
        title: clear_event_log Response
        payload:
          $ref: '#/components/schemas/clear_event_log_Response'
        x-omniuart:
          kind: response
          command: clear_event_log
          timeout_ms: 3000
          id: 160
  omniuart/cmd/get_self_test_result:
    publish:
      summary: 'Send command get_self_test_result (ID: 0x10)'
      description: Result of the last self-test
      message:
        name: get_self_test_result_Message
        title: get_self_test_result Command
        description: Result of the last self-test
        payload:
          $ref: '#/components/schemas/get_self_test_result_Request'
        x-omniuart:
          kind: command
          name: get_self_test_result
          id: 16
          safety: read_only
          tags:
          - Test and reset
  omniuart/resp/get_self_test_result:
    subscribe:
      summary: Receive response for get_self_test_result
      description: Decoded async payload stream from device after command get_self_test_result
      message:
        name: get_self_test_result_Response_Message
        title: get_self_test_result Response
        payload:
          $ref: '#/components/schemas/get_self_test_result_Response'
        x-omniuart:
          kind: response
          command: get_self_test_result
          timeout_ms: 500
          id: 144
  omniuart/cmd/run_self_test:
    publish:
      summary: 'Send command run_self_test (ID: 0x20)'
      description: Check every sensor
      message:
        name: run_self_test_Message
        title: run_self_test Command
        description: Check every sensor
        payload:
          $ref: '#/components/schemas/run_self_test_Request'
        x-omniuart:
          kind: command
          name: run_self_test
          id: 32
          safety: idempotent
          tags:
          - Test and reset
  omniuart/resp/run_self_test:
    subscribe:
      summary: Receive response for run_self_test
      description: Decoded async payload stream from device after command run_self_test
      message:
        name: run_self_test_Response_Message
        title: run_self_test Response
        payload:
          $ref: '#/components/schemas/run_self_test_Response'
        x-omniuart:
          kind: response
          command: run_self_test
          timeout_ms: 3000
          id: 160
  omniuart/cmd/restart:
    publish:
      summary: 'Send command restart (ID: 0x20)'
      description: Restart the sensor
      message:
        name: restart_Message
        title: restart Command
        description: Restart the sensor
        payload:
          $ref: '#/components/schemas/restart_Request'
        x-omniuart:
          kind: command
          name: restart
          id: 32
          safety: destructive
          safety_reason: The sensor stops measuring for a few seconds.
          tags:
          - Test and reset
          - ui:restarts
  omniuart/resp/restart:
    subscribe:
      summary: Receive response for restart
      description: Decoded async payload stream from device after command restart
      message:
        name: restart_Response_Message
        title: restart Response
        payload:
          $ref: '#/components/schemas/restart_Response'
        x-omniuart:
          kind: response
          command: restart
          timeout_ms: 3000
          id: 160
  omniuart/cmd/factory_reset:
    publish:
      summary: 'Send command factory_reset (ID: 0x20)'
      description: Return to the settings from the factory
      message:
        name: factory_reset_Message
        title: factory_reset Command
        description: Return to the settings from the factory
        payload:
          $ref: '#/components/schemas/factory_reset_Request'
        x-omniuart:
          kind: command
          name: factory_reset
          id: 32
          safety: destructive
          safety_reason: Every setting is lost. The log and the clock stay.
          tags:
          - Test and reset
  omniuart/resp/factory_reset:
    subscribe:
      summary: Receive response for factory_reset
      description: Decoded async payload stream from device after command factory_reset
      message:
        name: factory_reset_Response_Message
        title: factory_reset Response
        payload:
          $ref: '#/components/schemas/factory_reset_Response'
        x-omniuart:
          kind: response
          command: factory_reset
          timeout_ms: 3000
          id: 160
  omniuart/telemetry/air_report:
    subscribe:
      summary: 'Unsolicited telemetry message air_report (ID: 0x70)'
      description: Sent by the sensor itself when automatic reports are on
      message:
        name: air_report_Telemetry_Message
        title: air_report Telemetry
        description: Sent by the sensor itself when automatic reports are on
        payload:
          $ref: '#/components/schemas/air_report_Telemetry'
        x-omniuart:
          kind: telemetry
          name: air_report
          id: 112
components:
  messages: {}
  schemas:
    get_device_name_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_device_name
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 257
      description: A name of your choice
    get_device_name_Response:
      type: object
      properties:
        device_name:
          type: string
          x-omniuart:
            type: string
      description: Decoded response frame payload for get_device_name
    set_device_name_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_device_name
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 257
        device_name:
          type: string
          x-omniuart:
            type: string
      description: A name of your choice
    set_device_name_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_device_name
    get_serial_number_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_serial_number
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 258
      description: Factory serial number
    get_serial_number_Response:
      type: object
      properties:
        serial_number:
          type: string
          x-omniuart:
            type: string
      description: Decoded response frame payload for get_serial_number
    get_model_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_model
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 259
      description: Model
    get_model_Response:
      type: object
      properties:
        model:
          type: string
          x-omniuart:
            type: string
      description: Decoded response frame payload for get_model
    get_firmware_version_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_firmware_version
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 260
      description: Installed firmware
    get_firmware_version_Response:
      type: object
      properties:
        firmware_version:
          type: string
          x-omniuart:
            type: string
      description: Decoded response frame payload for get_firmware_version
    get_hardware_version_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_hardware_version
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 261
      description: Circuit board version
    get_hardware_version_Response:
      type: object
      properties:
        hardware_version:
          type: string
          x-omniuart:
            type: string
      description: Decoded response frame payload for get_hardware_version
    get_location_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_location
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 262
      description: Where the sensor is
    get_location_Response:
      type: object
      properties:
        location:
          type: string
          x-omniuart:
            type: string
      description: Decoded response frame payload for get_location
    set_location_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_location
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 262
        location:
          type: string
          x-omniuart:
            type: string
      description: Where the sensor is
    set_location_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_location
    get_temperature_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_temperature
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 513
      description: Air temperature
    get_temperature_Response:
      type: object
      properties:
        temperature:
          type: number
          x-unit: "\xB0C"
          x-omniuart:
            type: float32
            endian: big
            unit: "\xB0C"
      description: Decoded response frame payload for get_temperature
    get_humidity_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_humidity
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 514
      description: Relative humidity
    get_humidity_Response:
      type: object
      properties:
        humidity:
          type: number
          x-unit: '%'
          x-omniuart:
            type: float32
            endian: big
            unit: '%'
      description: Decoded response frame payload for get_humidity
    get_pressure_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_pressure
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 515
      description: Air pressure
    get_pressure_Response:
      type: object
      properties:
        pressure:
          type: number
          x-unit: hPa
          x-omniuart:
            type: float32
            endian: big
            unit: hPa
      description: Decoded response frame payload for get_pressure
    get_dew_point_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_dew_point
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 516
      description: Calculated from temperature and humidity
    get_dew_point_Response:
      type: object
      properties:
        dew_point:
          type: number
          x-unit: "\xB0C"
          x-omniuart:
            type: float32
            endian: big
            unit: "\xB0C"
      description: Decoded response frame payload for get_dew_point
    get_temperature_offset_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_temperature_offset
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 517
      description: Added to each temperature reading
    get_temperature_offset_Response:
      type: object
      properties:
        temperature_offset:
          type: number
          x-unit: "\xB0C"
          x-omniuart:
            type: float32
            endian: big
            unit: "\xB0C"
      description: Decoded response frame payload for get_temperature_offset
    set_temperature_offset_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_temperature_offset
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 517
        temperature_offset:
          type: number
          x-unit: "\xB0C"
          minimum: -5.0
          maximum: 5.0
          x-omniuart:
            type: float32
            endian: big
            min: -5.0
            max: 5.0
            unit: "\xB0C"
      description: Added to each temperature reading
    set_temperature_offset_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_temperature_offset
    get_humidity_offset_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_humidity_offset
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 518
      description: Added to each humidity reading
    get_humidity_offset_Response:
      type: object
      properties:
        humidity_offset:
          type: number
          x-unit: '%'
          x-omniuart:
            type: float32
            endian: big
            unit: '%'
      description: Decoded response frame payload for get_humidity_offset
    set_humidity_offset_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_humidity_offset
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 518
        humidity_offset:
          type: number
          x-unit: '%'
          minimum: -10.0
          maximum: 10.0
          x-omniuart:
            type: float32
            endian: big
            min: -10.0
            max: 10.0
            unit: '%'
      description: Added to each humidity reading
    set_humidity_offset_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_humidity_offset
    get_air_quality_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_air_quality
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 769
      description: The worst of the readings in this group
    get_air_quality_Response:
      type: object
      properties:
        air_quality:
          type: string
          enum:
          - 0
          - 1
          - 2
          - 3
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: Good
            - value: 1
              label: Fair
            - value: 2
              label: Poor
            - value: 3
              label: Very poor
      description: Decoded response frame payload for get_air_quality
    get_co2_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_co2
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 770
      description: Carbon dioxide
    get_co2_Response:
      type: object
      properties:
        co2:
          type: integer
          x-unit: ppm
          x-omniuart:
            type: uint16
            endian: big
            unit: ppm
      description: Decoded response frame payload for get_co2
    get_voc_index_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_voc_index
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 771
      description: Volatile organic compounds, 100 is normal
    get_voc_index_Response:
      type: object
      properties:
        voc_index:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
      description: Decoded response frame payload for get_voc_index
    get_nox_index_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_nox_index
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 772
      description: Nitrogen oxides, 1 is normal
    get_nox_index_Response:
      type: object
      properties:
        nox_index:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
      description: Decoded response frame payload for get_nox_index
    get_particles_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_particles
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 773
      description: Particles in the air
    get_particles_Response:
      type: object
      properties:
        pm1:
          type: number
          x-unit: "\xB5g/m\xB3"
          x-omniuart:
            type: float32
            endian: big
            unit: "\xB5g/m\xB3"
        pm2_5:
          type: number
          x-unit: "\xB5g/m\xB3"
          x-omniuart:
            type: float32
            endian: big
            unit: "\xB5g/m\xB3"
        pm10:
          type: number
          x-unit: "\xB5g/m\xB3"
          x-omniuart:
            type: float32
            endian: big
            unit: "\xB5g/m\xB3"
      description: Decoded response frame payload for get_particles
    get_co2_alarm_limit_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_co2_alarm_limit
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 774
      description: The alarm starts at this level
    get_co2_alarm_limit_Response:
      type: object
      properties:
        co2_alarm_limit:
          type: integer
          x-unit: ppm
          x-omniuart:
            type: uint16
            endian: big
            unit: ppm
      description: Decoded response frame payload for get_co2_alarm_limit
    set_co2_alarm_limit_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_co2_alarm_limit
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 774
        co2_alarm_limit:
          type: integer
          x-unit: ppm
          minimum: 600.0
          maximum: 5000.0
          x-omniuart:
            type: uint16
            endian: big
            min: 600.0
            max: 5000.0
            unit: ppm
      description: The alarm starts at this level
    set_co2_alarm_limit_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_co2_alarm_limit
    get_fan_mode_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_fan_mode
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 775
      description: The fan that moves air past the particle sensor
    get_fan_mode_Response:
      type: object
      properties:
        fan_mode:
          type: string
          enum:
          - 0
          - 1
          - 2
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: 'Off'
            - value: 1
              label: Automatic
            - value: 2
              label: Always on
      description: Decoded response frame payload for get_fan_mode
    set_fan_mode_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_fan_mode
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 775
        fan_mode:
          type: string
          enum:
          - 0
          - 1
          - 2
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: 'Off'
            - value: 1
              label: Automatic
            - value: 2
              label: Always on
      description: The fan that moves air past the particle sensor
    set_fan_mode_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_fan_mode
    calibrate_co2_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for calibrate_co2
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 776
      description: Set the CO2 sensor to outdoor air
    calibrate_co2_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for calibrate_co2
    get_presence_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_presence
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1025
      description: Somebody is in the room
    get_presence_Response:
      type: object
      properties:
        presence:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: Empty
            - value: 1
              label: Occupied
      description: Decoded response frame payload for get_presence
    get_movement_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_movement
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1026
      description: How the person moves
    get_movement_Response:
      type: object
      properties:
        movement:
          type: string
          enum:
          - 0
          - 1
          - 2
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: None
            - value: 1
              label: Still
            - value: 2
              label: Moving
      description: Decoded response frame payload for get_movement
    get_distance_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_distance
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1027
      description: To the nearest person
    get_distance_Response:
      type: object
      properties:
        distance:
          type: number
          x-unit: m
          x-omniuart:
            type: float32
            endian: big
            unit: m
      description: Decoded response frame payload for get_distance
    get_people_count_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_people_count
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1028
      description: People in the room
    get_people_count_Response:
      type: object
      properties:
        people_count:
          type: integer
          x-omniuart:
            type: uint8
      description: Decoded response frame payload for get_people_count
    get_breathing_rate_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_breathing_rate
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1029
      description: Of a person who sits still, or 0
    get_breathing_rate_Response:
      type: object
      properties:
        breathing_rate:
          type: integer
          x-unit: per minute
          x-omniuart:
            type: uint8
            unit: per minute
      description: Decoded response frame payload for get_breathing_rate
    get_presence_sensitivity_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_presence_sensitivity
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1030
      description: Higher finds smaller movements
    get_presence_sensitivity_Response:
      type: object
      properties:
        presence_sensitivity:
          type: integer
          x-unit: '%'
          x-omniuart:
            type: uint8
            unit: '%'
      description: Decoded response frame payload for get_presence_sensitivity
    set_presence_sensitivity_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_presence_sensitivity
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1030
        presence_sensitivity:
          type: integer
          x-unit: '%'
          minimum: 0.0
          maximum: 100.0
          x-omniuart:
            type: uint8
            min: 0.0
            max: 100.0
            unit: '%'
      description: Higher finds smaller movements
    set_presence_sensitivity_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_presence_sensitivity
    get_detection_range_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_detection_range
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1031
      description: People further away are ignored
    get_detection_range_Response:
      type: object
      properties:
        detection_range:
          type: number
          x-unit: m
          x-omniuart:
            type: float32
            endian: big
            unit: m
      description: Decoded response frame payload for get_detection_range
    set_detection_range_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_detection_range
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1031
        detection_range:
          type: number
          x-unit: m
          minimum: 0.5
          maximum: 8.0
          x-omniuart:
            type: float32
            endian: big
            min: 0.5
            max: 8.0
            unit: m
      description: People further away are ignored
    set_detection_range_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_detection_range
    get_empty_delay_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_empty_delay
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1032
      description: Time without a person before the room is empty
    get_empty_delay_Response:
      type: object
      properties:
        empty_delay:
          type: integer
          x-unit: s
          x-omniuart:
            type: uint16
            endian: big
            unit: s
      description: Decoded response frame payload for get_empty_delay
    set_empty_delay_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_empty_delay
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1032
        empty_delay:
          type: integer
          x-unit: s
          minimum: 5.0
          maximum: 3600.0
          x-omniuart:
            type: uint16
            endian: big
            min: 5.0
            max: 3600.0
            unit: s
      description: Time without a person before the room is empty
    set_empty_delay_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_empty_delay
    get_light_level_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_light_level
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1281
      description: Light in the room
    get_light_level_Response:
      type: object
      properties:
        light_level:
          type: number
          x-unit: lx
          x-omniuart:
            type: float32
            endian: big
            unit: lx
      description: Decoded response frame payload for get_light_level
    get_colour_temperature_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_colour_temperature
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1282
      description: Colour of the light
    get_colour_temperature_Response:
      type: object
      properties:
        colour_temperature:
          type: integer
          x-unit: K
          x-omniuart:
            type: uint16
            endian: big
            unit: K
      description: Decoded response frame payload for get_colour_temperature
    get_sound_level_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_sound_level
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1283
      description: Sound in the room. No sound is recorded.
    get_sound_level_Response:
      type: object
      properties:
        sound_level:
          type: number
          x-unit: dB
          x-omniuart:
            type: float32
            endian: big
            unit: dB
      description: Decoded response frame payload for get_sound_level
    get_status_light_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_status_light
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1284
      description: The light on the front
    get_status_light_Response:
      type: object
      properties:
        status_light:
          type: string
          enum:
          - 0
          - 1
          - 2
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: 'Off'
            - value: 1
              label: Dim
            - value: 2
              label: Bright
      description: Decoded response frame payload for get_status_light
    set_status_light_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_status_light
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1284
        status_light:
          type: string
          enum:
          - 0
          - 1
          - 2
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: 'Off'
            - value: 1
              label: Dim
            - value: 2
              label: Bright
      description: The light on the front
    set_status_light_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_status_light
    get_status_light_colour_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_status_light_colour
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1285
      description: Red, green and blue
    get_status_light_colour_Response:
      type: object
      properties:
        red:
          type: integer
          x-omniuart:
            type: uint8
        green:
          type: integer
          x-omniuart:
            type: uint8
        blue:
          type: integer
          x-omniuart:
            type: uint8
      description: Decoded response frame payload for get_status_light_colour
    set_status_light_colour_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_status_light_colour
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1285
        red:
          type: integer
          minimum: 0.0
          maximum: 255.0
          x-omniuart:
            type: uint8
            min: 0.0
            max: 255.0
        green:
          type: integer
          minimum: 0.0
          maximum: 255.0
          x-omniuart:
            type: uint8
            min: 0.0
            max: 255.0
        blue:
          type: integer
          minimum: 0.0
          maximum: 255.0
          x-omniuart:
            type: uint8
            min: 0.0
            max: 255.0
      description: Red, green and blue
    set_status_light_colour_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_status_light_colour
    get_clock_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_clock
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1537
      description: The sensor's clock
    get_clock_Response:
      type: object
      properties:
        clock:
          type: integer
          x-unit: seconds since 1970-01-01
          x-omniuart:
            type: uint32
            endian: big
            unit: seconds since 1970-01-01
      description: Decoded response frame payload for get_clock
    set_clock_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_clock
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1537
        clock:
          type: integer
          x-unit: seconds since 1970-01-01
          x-omniuart:
            type: uint32
            endian: big
            unit: seconds since 1970-01-01
      description: The sensor's clock
    set_clock_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_clock
    get_time_zone_hours_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_time_zone_hours
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1538
      description: Hours from UTC
    get_time_zone_hours_Response:
      type: object
      properties:
        time_zone_hours:
          type: integer
          x-omniuart:
            type: int8
      description: Decoded response frame payload for get_time_zone_hours
    set_time_zone_hours_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_time_zone_hours
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1538
        time_zone_hours:
          type: integer
          minimum: -12.0
          maximum: 14.0
          x-omniuart:
            type: int8
            min: -12.0
            max: 14.0
      description: Hours from UTC
    set_time_zone_hours_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_time_zone_hours
    get_time_zone_minutes_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_time_zone_minutes
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1539
      description: Minutes added to the hours
    get_time_zone_minutes_Response:
      type: object
      properties:
        time_zone_minutes:
          type: integer
          x-omniuart:
            type: int8
      description: Decoded response frame payload for get_time_zone_minutes
    set_time_zone_minutes_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_time_zone_minutes
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1539
        time_zone_minutes:
          type: integer
          minimum: 0.0
          maximum: 59.0
          x-omniuart:
            type: int8
            min: 0.0
            max: 59.0
      description: Minutes added to the hours
    set_time_zone_minutes_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_time_zone_minutes
    get_uptime_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_uptime
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1540
      description: Since the last restart
    get_uptime_Response:
      type: object
      properties:
        uptime:
          type: integer
          x-unit: s
          x-omniuart:
            type: uint32
            endian: big
            unit: s
      description: Decoded response frame payload for get_uptime
    get_display_brightness_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_display_brightness
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1793
      description: Backlight
    get_display_brightness_Response:
      type: object
      properties:
        display_brightness:
          type: integer
          x-unit: '%'
          x-omniuart:
            type: uint8
            unit: '%'
      description: Decoded response frame payload for get_display_brightness
    set_display_brightness_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_display_brightness
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1793
        display_brightness:
          type: integer
          x-unit: '%'
          minimum: 0.0
          maximum: 100.0
          x-omniuart:
            type: uint8
            min: 0.0
            max: 100.0
            unit: '%'
      description: Backlight
    set_display_brightness_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_display_brightness
    get_temperature_unit_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_temperature_unit
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1794
      description: On the sensor's own display
    get_temperature_unit_Response:
      type: object
      properties:
        temperature_unit:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: Celsius
            - value: 1
              label: Fahrenheit
      description: Decoded response frame payload for get_temperature_unit
    set_temperature_unit_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_temperature_unit
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1794
        temperature_unit:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: Celsius
            - value: 1
              label: Fahrenheit
      description: On the sensor's own display
    set_temperature_unit_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_temperature_unit
    get_display_text_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_display_text
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1795
      description: What the display shows now
    get_display_text_Response:
      type: object
      properties:
        line_1:
          type: string
          x-omniuart:
            type: string
            length: 16
        line_2:
          type: string
          x-omniuart:
            type: string
            length: 16
      description: Decoded response frame payload for get_display_text
    press_button_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for press_button
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 1796
        button:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: A
            - value: 1
              label: B
        press:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: Short
            - value: 1
              label: Long
      description: 'The same as a press of the button on the sensor. A: next page,
        long: change the unit. B: page before, long: silence the alarm.'
    press_button_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for press_button
    get_alarm_state_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_alarm_state
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2049
      description: The alarm that is active
    get_alarm_state_Response:
      type: object
      properties:
        alarm_state:
          type: string
          enum:
          - 0
          - 1
          - 2
          - 3
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: None
            - value: 1
              label: CO2 high
            - value: 2
              label: Temperature high
            - value: 3
              label: Battery low
      description: Decoded response frame payload for get_alarm_state
    get_temperature_alarm_limit_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_temperature_alarm_limit
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2050
      description: The alarm starts at this temperature
    get_temperature_alarm_limit_Response:
      type: object
      properties:
        temperature_alarm_limit:
          type: number
          x-unit: "\xB0C"
          x-omniuart:
            type: float32
            endian: big
            unit: "\xB0C"
      description: Decoded response frame payload for get_temperature_alarm_limit
    set_temperature_alarm_limit_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_temperature_alarm_limit
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2050
        temperature_alarm_limit:
          type: number
          x-unit: "\xB0C"
          minimum: -20.0
          maximum: 60.0
          x-omniuart:
            type: float32
            endian: big
            min: -20.0
            max: 60.0
            unit: "\xB0C"
      description: The alarm starts at this temperature
    set_temperature_alarm_limit_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_temperature_alarm_limit
    get_alarm_sound_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_alarm_sound
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2051
      description: Sound the buzzer in an alarm
    get_alarm_sound_Response:
      type: object
      properties:
        alarm_sound:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: 'Off'
            - value: 1
              label: 'On'
      description: Decoded response frame payload for get_alarm_sound
    set_alarm_sound_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_alarm_sound
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2051
        alarm_sound:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: 'Off'
            - value: 1
              label: 'On'
      description: Sound the buzzer in an alarm
    set_alarm_sound_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_alarm_sound
    get_alarm_volume_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_alarm_volume
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2052
      description: Buzzer volume
    get_alarm_volume_Response:
      type: object
      properties:
        alarm_volume:
          type: integer
          x-unit: '%'
          x-omniuart:
            type: uint8
            unit: '%'
      description: Decoded response frame payload for get_alarm_volume
    set_alarm_volume_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_alarm_volume
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2052
        alarm_volume:
          type: integer
          x-unit: '%'
          minimum: 0.0
          maximum: 100.0
          x-omniuart:
            type: uint8
            min: 0.0
            max: 100.0
            unit: '%'
      description: Buzzer volume
    set_alarm_volume_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_alarm_volume
    test_buzzer_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for test_buzzer
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2053
      description: Sound the buzzer for one second
    test_buzzer_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for test_buzzer
    get_battery_level_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_battery_level
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2305
      description: Charge that is left
    get_battery_level_Response:
      type: object
      properties:
        battery_level:
          type: integer
          x-unit: '%'
          x-omniuart:
            type: uint8
            unit: '%'
      description: Decoded response frame payload for get_battery_level
    get_battery_voltage_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_battery_voltage
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2306
      description: Battery voltage
    get_battery_voltage_Response:
      type: object
      properties:
        battery_voltage:
          type: number
          x-unit: V
          x-omniuart:
            type: float32
            endian: big
            unit: V
      description: Decoded response frame payload for get_battery_voltage
    get_power_source_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_power_source
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2307
      description: What powers the sensor now
    get_power_source_Response:
      type: object
      properties:
        power_source:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: Battery
            - value: 1
              label: USB
      description: Decoded response frame payload for get_power_source
    get_low_power_mode_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_low_power_mode
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2308
      description: Measure less often to save the battery
    get_low_power_mode_Response:
      type: object
      properties:
        low_power_mode:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: 'Off'
            - value: 1
              label: 'On'
      description: Decoded response frame payload for get_low_power_mode
    set_low_power_mode_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_low_power_mode
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2308
        low_power_mode:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: 'Off'
            - value: 1
              label: 'On'
      description: Measure less often to save the battery
    set_low_power_mode_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_low_power_mode
    get_measurement_interval_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_measurement_interval
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2309
      description: Time between measurements
    get_measurement_interval_Response:
      type: object
      properties:
        measurement_interval:
          type: integer
          x-unit: s
          x-omniuart:
            type: uint16
            endian: big
            unit: s
      description: Decoded response frame payload for get_measurement_interval
    set_measurement_interval_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_measurement_interval
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2309
        measurement_interval:
          type: integer
          x-unit: s
          minimum: 1.0
          maximum: 3600.0
          x-omniuart:
            type: uint16
            endian: big
            min: 1.0
            max: 3600.0
            unit: s
      description: Time between measurements
    set_measurement_interval_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_measurement_interval
    get_wifi_name_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_wifi_name
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2561
      description: Wi-Fi network
    get_wifi_name_Response:
      type: object
      properties:
        wifi_name:
          type: string
          x-omniuart:
            type: string
      description: Decoded response frame payload for get_wifi_name
    set_wifi_name_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_wifi_name
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2561
        wifi_name:
          type: string
          x-omniuart:
            type: string
      description: Wi-Fi network
    set_wifi_name_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_wifi_name
    set_wifi_password_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_wifi_password
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2562
        wifi_password:
          type: string
          x-omniuart:
            type: string
      description: Can be written, but never read back
    set_wifi_password_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_wifi_password
    get_signal_strength_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_signal_strength
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2563
      description: Wi-Fi signal
    get_signal_strength_Response:
      type: object
      properties:
        signal_strength:
          type: integer
          x-unit: dBm
          x-omniuart:
            type: int8
            unit: dBm
      description: Decoded response frame payload for get_signal_strength
    get_ip_address_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_ip_address
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2564
      description: Given by the network
    get_ip_address_Response:
      type: object
      properties:
        ip_address:
          type: string
          x-omniuart:
            type: string
      description: Decoded response frame payload for get_ip_address
    get_server_address_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_server_address
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2565
      description: Where the readings go
    get_server_address_Response:
      type: object
      properties:
        server_address:
          type: string
          x-omniuart:
            type: string
      description: Decoded response frame payload for get_server_address
    set_server_address_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_server_address
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2565
        server_address:
          type: string
          x-omniuart:
            type: string
      description: Where the readings go
    set_server_address_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_server_address
    get_automatic_reports_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_automatic_reports
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2566
      description: Send an air_report message by itself, at most every 5 seconds
    get_automatic_reports_Response:
      type: object
      properties:
        automatic_reports:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: 'Off'
            - value: 1
              label: 'On'
      description: Decoded response frame payload for get_automatic_reports
    set_automatic_reports_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_automatic_reports
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2566
        automatic_reports:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: 'Off'
            - value: 1
              label: 'On'
      description: Send an air_report message by itself, at most every 5 seconds
    set_automatic_reports_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_automatic_reports
    get_settings_lock_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_settings_lock
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2817
      description: When locked, the sensor refuses every other change
    get_settings_lock_Response:
      type: object
      properties:
        settings_lock:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: Unlocked
            - value: 1
              label: Locked
      description: Decoded response frame payload for get_settings_lock
    set_settings_lock_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_settings_lock
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2817
        settings_lock:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: Unlocked
            - value: 1
              label: Locked
      description: When locked, the sensor refuses every other change
    set_settings_lock_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_settings_lock
    get_server_certificate_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_server_certificate
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2818
      description: Certificate of the server, in several packets
    get_server_certificate_Response:
      type: object
      properties:
        packet:
          type: string
          pattern: ^[0-9a-fA-F]*$
          x-omniuart:
            type: bytes
      description: Decoded response frame payload for get_server_certificate
    set_server_certificate_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for set_server_certificate
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 2818
        packet:
          type: string
          pattern: ^[0-9a-fA-F]*$
          x-omniuart:
            type: bytes
      description: Certificate of the server, in several packets
    set_server_certificate_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for set_server_certificate
    allow_update_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for allow_update
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 3073
      description: 'Step 1: open the update window'
    allow_update_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for allow_update
    erase_update_storage_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for erase_update_storage
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 3074
      description: 'Step 2: make room for the new image'
    erase_update_storage_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for erase_update_storage
    write_firmware_image_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for write_firmware_image
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 3075
        offset:
          type: integer
          x-omniuart:
            type: uint32
            endian: big
        data:
          type: string
          pattern: ^[0-9a-fA-F]{512}$
          x-omniuart:
            type: bytes
            length: 256
      description: 'Step 3: the new image, in blocks of 256 bytes'
    write_firmware_image_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for write_firmware_image
    install_firmware_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for install_firmware
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 3076
      description: 'Step 4: start the new image'
    install_firmware_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for install_firmware
    get_event_log_size_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_event_log_size
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 3329
      description: Also starts the log from the beginning
    get_event_log_size_Response:
      type: object
      properties:
        size:
          type: integer
          x-unit: bytes
          x-omniuart:
            type: uint32
            endian: big
            unit: bytes
      description: Decoded response frame payload for get_event_log_size
    read_event_log_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for read_event_log
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 3330
      description: The next part of the log
    read_event_log_Response:
      type: object
      properties:
        data:
          type: string
          pattern: ^[0-9a-fA-F]*$
          x-omniuart:
            type: bytes
      description: Decoded response frame payload for read_event_log
    clear_event_log_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for clear_event_log
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 3331
      description: Erase the log
    clear_event_log_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for clear_event_log
    get_self_test_result_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 16
          description: Opcode ID for get_self_test_result
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 3585
      description: Result of the last self-test
    get_self_test_result_Response:
      type: object
      properties:
        self_test_result:
          type: string
          enum:
          - 0
          - 1
          - 2
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: Not run
            - value: 1
              label: Passed
            - value: 2
              label: Failed
      description: Decoded response frame payload for get_self_test_result
    run_self_test_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for run_self_test
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 3586
      description: Check every sensor
    run_self_test_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for run_self_test
    restart_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for restart
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 3587
      description: Restart the sensor
    restart_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for restart
    factory_reset_Request:
      type: object
      properties:
        command_id:
          type: integer
          const: 32
          description: Opcode ID for factory_reset
          x-omniuart:
            role: command_id
        item:
          type: integer
          x-omniuart:
            type: uint16
            endian: big
            fixed: 3588
      description: Return to the settings from the factory
    factory_reset_Response:
      type: object
      properties: {}
      description: Decoded response frame payload for factory_reset
    air_report_Telemetry:
      type: object
      properties:
        temperature:
          type: number
          x-unit: "\xB0C"
          x-omniuart:
            type: float32
            endian: big
            unit: "\xB0C"
        humidity:
          type: number
          x-unit: '%'
          x-omniuart:
            type: float32
            endian: big
            unit: '%'
        co2:
          type: integer
          x-unit: ppm
          x-omniuart:
            type: uint16
            endian: big
            unit: ppm
        presence:
          type: string
          enum:
          - 0
          - 1
          x-omniuart:
            type: enum
            options:
            - value: 0
              label: Empty
            - value: 1
              label: Occupied
      description: Sent by the sensor itself when automatic reports are on

```
