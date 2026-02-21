# opensim-model-merge

```bash
uv venv
source .venv/bin/activate
uv pip install -e .
```

## Mirror geometry
DAS Arm:
```bash
python mirror-geometry.py --files "rscapula.vtp,rclavicle.vtp,r_hand.vtp,rhumerus.vtp,rradius.vtp,rulna.vtp" --geometry_dir "models/das3/Geometry" --output_dir "output/Geometry"

Scapulothoracic Arm:
```bash
python mirror-geometry.py --files "clavicle.vtp,groundspine.vtp,humerus.vtp,radius.vtp,scapula.vtp,thorax.vtp,ulna.vtp" --geometry_dir "models/scapulothoracic/Geometry" --output_dir "output/scapulothoracic/Geometry" --add_prefix "r_"
```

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
