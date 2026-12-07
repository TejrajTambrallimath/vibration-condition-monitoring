# Project Diagrams

This folder contains five generated PNG diagrams prepared to explain the vibration-based condition-monitoring prototype.

## Uploaded diagram files

| File | Description |
|---|---|
| `system_architecture.png` | Overall system architecture |
| `software_workflow.png` | Offline dataset/model workflow and live monitoring workflow |
| `vibration_data_acquisition.png` | Vibration acquisition, 100-sample segmentation and six time-domain features |
| `machine_learning_workflow.png` | Model training, recording-wise validation, comparison and live deployment |
| `hardware_interfacing_diagram.png` | Conceptual hardware interfacing and GPIO/power-path illustration |

## Important interpretation notes

- These PNGs are explanatory diagrams, not editable circuit-design source files.
- The hardware interfacing diagram is a draft illustration. It must be checked against the actual physical wiring before being called a verified circuit schematic.
- GPIO assignments shown in diagrams are based on the software configuration; photographs alone do not establish every pin connection.
- Do not infer that an ESP32 is used as a project controller. The blue board beneath the Raspberry Pi in the photographs is a GPIO breakout/connection board.
- Use the diagrams to explain the workflow, but treat the source code, raw recordings and verified project records as the authority for implementation details.
