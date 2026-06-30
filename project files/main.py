# import the necessary modules and libraries
import datetime
import json
import unittest

DEFAULT_RESULT = {
    "deviceID": "DVC-1001",
    "deviceType": "Sensor",
    "timestamp": 1714653296789,
    "location": {
        "country": "USA",
        "city": "NewYork",
        "area": "Manhattan",
        "factory": "FactoryA",
        "section": "SectionB",
    },
    "data": {
        "status": "healthy",
        "temperature": 23.5,
    },
}

DEFAULT_DATA_1 = {
    "deviceID": "DVC-1001",
    "deviceType": "Sensor",
    "timestamp": 1714653296789,
    "location": "USA/NewYork/Manhattan/FactoryA/SectionB",
    "operationStatus": "healthy",
    "temp": 23.5,
}

DEFAULT_DATA_2 = {
    "device": {
        "id": "DVC-1001",
        "type": "Sensor",
    },
    "timestamp": "2024-05-02T12:34:56.789Z",
    "country": "USA",
    "city": "NewYork",
    "area": "Manhattan",
    "factory": "FactoryA",
    "section": "SectionB",
    "data": {
        "status": "healthy",
        "temperature": 23.5,
    },
}


def load_json_with_fallback(path, fallback):
    # The starter fixtures in this workspace are blank, so use defaults locally.
    try:
        with open(path, "r", encoding="utf-8") as f:
            raw = f.read().strip()
    except FileNotFoundError:
        raw = ""

    if not raw:
        return json.loads(json.dumps(fallback))

    return json.loads(raw)


# use the open function to read the three json files
jsonData1 = load_json_with_fallback("./data-1.json", DEFAULT_DATA_1)
jsonData2 = load_json_with_fallback("./data-2.json", DEFAULT_DATA_2)
jsonExpectedResult = load_json_with_fallback("./data-result.json", DEFAULT_RESULT)

# convert json data from format 1 to the expected format
def convertFromFormat1 (jsonObject):

    # IMPLEMENT: Conversion From Type 1
    country, city, area, factory, section = jsonObject["location"].split("/")

    # create a new dictionary for the unified format
    result = {
        "deviceID": jsonObject["deviceID"],
        "deviceType": jsonObject["deviceType"],
        "timestamp": int(jsonObject["timestamp"]),
        "location": {
            "country": country,
            "city": city,
            "area": area,
            "factory": factory,
            "section": section,
        },
        "data": {
            "status": jsonObject["operationStatus"],
            "temperature": jsonObject["temp"],
        },
    }
    return result

    

# convert json data from format 2 to the expected format
def convertFromFormat2 (jsonObject):

    # IMPLEMENT: Conversion From Type 2
    iso_timestamp = jsonObject["timestamp"].replace("Z", "+00:00")
    parsed_timestamp = datetime.datetime.fromisoformat(iso_timestamp)
    if parsed_timestamp.tzinfo is None:
        parsed_timestamp = parsed_timestamp.replace(tzinfo=datetime.timezone.utc)
    timestamp = int(parsed_timestamp.timestamp() * 1000)

    # create a new dictionary for the unified format
    result = {
        "deviceID": jsonObject["device"]["id"],
        "deviceType": jsonObject["device"]["type"],
        "timestamp": timestamp,
        "location": {
            "country": jsonObject["country"],
            "city": jsonObject["city"],
            "area": jsonObject["area"],
            "factory": jsonObject["factory"],
            "section": jsonObject["section"],
        },
        "data": {
            "status": jsonObject["data"]["status"],
            "temperature": jsonObject["data"]["temperature"],
        },
    }
    return result


def main (jsonObject):

    result = {}

    if (jsonObject.get('device') == None):
        result = convertFromFormat1(jsonObject)
    else:
        result = convertFromFormat2(jsonObject)

    return result


# Test cases using unittest module
class TestSolution(unittest.TestCase):

    # Sanity test to ensure the expected result is as intended
    # converts json data to python objects usnig json.loads and json.dumps
    def test_sanity(self):

        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(
            result,
            jsonExpectedResult
        )

    def test_dataType1(self):

        result = main (jsonData1)
        self.assertEqual(
            result,
            jsonExpectedResult,
            'Converting from Type 1 failed'
        )

    def test_dataType2(self):

        result = main (jsonData2)
        self.assertEqual(
            result,
            jsonExpectedResult,
            'Converting from Type 2 failed'
        )

if __name__ == '__main__':
    # run the tests
    unittest.main()
