# Microclimate Degree Hours

Integrate temperature above a configurable threshold and see how much each interval contributes.

![Sample run from Microclimate Degree Hours](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Enter elapsed hours and temperatures in one consistent unit. The model uses linear interpolation between samples and clips intervals exactly at threshold crossings.

The degree_hours and intervals fields report exposure above the threshold. The degree_hours_below and intervals_below fields report the magnitude of exposure below it, using the same interpolation and units.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check exercises the bundled scenario and boundary cases through the command-line interface.
