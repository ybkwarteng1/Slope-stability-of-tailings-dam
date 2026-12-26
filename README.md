# Tailings Slope Stability

How high can the water rise inside a tailings embankment before the slope becomes unsafe?

This project uses Python and Bishop's simplified method to answer that question for a hypothetical 10 m high embankment.

## Main result

!\[Lowest factor of safety against water level](water\_search.png)

|Water level (fraction of slope height)|Lowest factor of safety|
|-|-|
|0 (toe level)|1.926|
|0.2|1.858|
|0.4|1.727|
|0.6|1.531|
|0.8|1.307|
|1.0 (ground surface)|1.026|

To keep a factor of safety of at least 1.5, the water should stay below about **62% of the slope height**.

This applies only to the assumed slope in this project. It should not be used for a real dam.

## Slope and soil

|Property|Value|
|-|-|
|Slope height|10 m|
|Slope angle|2 horizontal to 1 vertical|
|Unit weight|18 kN/m³|
|Effective cohesion|10 kPa|
|Effective friction angle|30°|

These values were assumed, not measured.

## Files

|File|What it does|
|-|-|
|`slip\_circle.py`|Analyses one slip circle with the ordinary method and Bishop's method, draws the slope, and tests the effect of water on that circle|
|`water\_search.py`|Tests 248 slip circles at each water level and plots the lowest factor of safety|
|`verification.py`|Checks the method against a published problem, ACADS 1(a)|
|`EFFECT OF WATER LEVEL ON THE STABILITY OF A HYPOTHETICAL TAILINGS EMBANKMENT.pdf`|Full report with the method, results and limitations|

## How to run

You need Python 3 and matplotlib.

```
pip install matplotlib
python slip\_circle.py
python water\_search.py
python verification.py
```

## Checks

|Check|This project|Reference|
|-|-|-|
|Python against Excel, ordinary method, dry|1.846|1.846|
|ACADS 1(a), Bishop, dry|0.985|0.987 (Slide2), 1.00 (referee)|

The reference values are from the [Rocscience RS2 slope stability verification manual, part 1](https://www.rocscience.com/assets/verification-and-theory/RS2/RS2_SlopeStabilityVerification_Part1.pdf).

The water calculation has not yet been checked against a published example.

## Limitations

* Liquefaction is not considered, so a good factor of safety here does not prove that a real tailings dam is safe.
* The soil is uniform and its properties are assumed.
* The water level is a simple straight line.
* Only circles that pass through the toe and come out behind the crest are searched.
* The analysis is 2-D and does not include earthquakes.

## Next steps

* Check the water calculation against a published example
* Add soil layers
* Use a lower strength for liquefied tailings

## Author

Yaw Boakye Kwarteng, BSc Civil Engineering, KNUST, Ghana

## Acknowledgement

I used AI as a tutor for this project. It explained the methods, suggested much of the code and helped me find errors. I typed, ran and tested the programs myself. Claude also helped me draft the report and this README.

