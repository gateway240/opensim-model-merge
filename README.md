# opensim-model-merge

```bash
uv venv
source .venv/bin/activate
uv pip install -e .
```

## Mirror geometry and Model
DAS Arm:
```bash
python mirror-geometry.py -c "config_das.json"
python mirror-model.py -c "config_das.json"
```

Scapulothoracic Arm:
```bash
python mirror-geometry.py -c "config_scapulothoracic.json"
python mirror-model.py -c "config_scapulothoracic.json"
```

Empty Config:
```json
{
  "geometry_config": {
    "files": [
      {
        "source": "",
        "dest": ""
      }
    ],
    "input_dir": "",
    "output_dir": ""
  },
    "model": {
      "source": "",
      "dest": ""
    },
    "bodies": [
      {
        "source": "",
        "dest": ""
      }
    ],
    "joints": [
      {
        "source": "",
        "dest": "",
        "coordinates": [
          {
            "source": "",
            "dest": ""
          }
        ]
      }
    ],
    "input_dir": "",
    "output_dir": ""
  }
}
```
### Flipping dest and source
```
Find: `"dest"\s*:\s*"([^"]+)"\s*,?\s*\r?\n\s*"source"\s*:\s*"([^"]+)"`
Replace: `"dest": "$2",
"source": "$1"`
## Schema generation
Schema generation: https://www.freeformatter.com/xsd-generator.html#before-output
Use `Venitian Blinds` approach

```
 xsdata generate ./models/gait2392_millard2012muscle.osim
 xsdata generate ./models/gait2392_thelen2003muscle.osim  -p osim_model
 xsdata generate ./models/opensack_with_markers.osim
 xsdata generate models -p ./src/osim_schema --extensions osim

```

# Models

> NOTE: Convert models in to current form in OpenSim UI first!

- [OpenSim Models](https://github.com/opensim-org/opensim-models)
    - gait2352 (23 bodies, 52 muscles, no arms, head attached to torso)
    - gait2392 (23 bodies, 92 muscles, no arms, head attached to torso)
    - Rajagopal2016 (no core or upper body muscles, head attached to torso)
    - RajagopalLaiUhlrich2023 (no core or upper body muscles, head attached to torso)
    - FullBodyModel_Hamner2010_v2_0 (no core or upper body muscles, head attached to torso)
- [Lerner Knee](https://simtk.org/frs/?group_id=980) (knee adduction/abduction)
- [DAS3 Arm Model](https://simtk.org/projects/das) (proper arm modeling)
- [Scapulothoracic Arm Model](https://simtk.org/projects/scapulothoracic) (second arm model)
- [Full Body Model with Core Muscles](https://simtk.org/projects/spine_ribcage)
