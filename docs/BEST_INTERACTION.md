# Best interaction

## Human steering

The dev follow-up in Q-B-02 asked about older Camera Module 2 boards. V1 changed the product identity to Camera Module v1. The user meant a manufacturing revision within the same product.

The human directed a general correction

> Preserve the exact identity of the entity established in the conversation, including its product family, model and generation. References to older, newer, previous or updated versions of an entity do not imply a different product model or generation unless the conversation explicitly establishes that change. Distinguish changes within the same product from changes between different products.

Codex added the human's instruction to V2 while preserving V1 and its recordings. The recorded V2 rewrite was “Raspberry Pi Camera Module 2 sensor model before change”; Recall@5 for Q-B-02 was 1.0. Across the five dev follow-ups, Recall@5 rose from 0.800 for V1 to 1.000 for V2. The bounded experiment also exposed topic-switch and ambiguous-reference limitations.

The human then set the boundary for further work

> V2 is permanently frozen as the official LLM Row B prompt. Do not tune it further.

This decision kept a small dev sample from becoming a repeated tuning target. Work moved to the deterministic path. The recorded camera interaction below shows the resulting behavior in a real session.

## Recorded camera conversation

## Turn 1

Question: which sensor do the newer Camera Module 2 boards use?

Retrieval query: which sensor do the newer Camera Module 2 boards use?

Answer: Camera Module 2 boards manufactured from November 2026 use the Sony IMX355 sensor [1].

Provenance: gemini_replay, original_no_history. Recording set `demo`, session `camera`.

Retrieved IDs

- `camera:hardware-specifications:007`
- `camera-module-2:sensor-change:001`
- `camera-module-2:sensor-change-updating-your-linux-driver:001`
- `camera-module-2:sensor-change-identifying-the-sensor:001`
- `camera:hardware-specifications:003`

Cited passages

[1] `camera:hardware-specifications:007` — https://www.raspberrypi.com/documentation/accessories/camera.html

```text
Camera Module hardware > Hardware specifications

Note | Camera Module 2s manufactured from November 2026 use the Sony IMX355 sensor instead of the Sony IMX219. Both sensors have the same 8-megapixel resolution. For more information, including how to identify which sensor your camera module uses, see Sensor change.
```

## Turn 2

Question: what sensor did the older ones use before the change?

Retrieval query: What sensor did older Camera Module 2 boards use before the November 2026 manufacturing change

Answer: Camera Module 2s manufactured before November 2026 used the Sony IMX219 sensor [1].

Provenance: gemini_replay, rewrite_replay. Recording set `demo`, session `camera`.

Retrieved IDs

- `camera-module-2:sensor-change:001`
- `camera:hardware-specifications:007`
- `camera-module-2:sensor-change-identifying-the-sensor:001`
- `camera-module-2:sensor-change-updating-your-linux-driver:001`
- `camera:hardware-specifications:002`

Cited passages

[1] `camera-module-2:sensor-change:001` — https://www.raspberrypi.com/documentation/accessories/camera-module-2.html

```text
Camera Module 2 > Sensor change

Camera Module 2s manufactured before November 2026 use the Sony IMX219 sensor. Camera modules manufactured from November 2026 use the Sony IMX355 sensor.

The IMX355 sensor offers the same 8-megapixel resolution as the IMX219, but benefits from improved tuning algorithms that provide better colour reproduction.
```

The first turn establishes Camera Module 2. The follow-up asks about the older boards without naming the product. The recorded rewrite preserves that identity and the manufacturing-change qualification. The cited passage explicitly distinguishes IMX219 and IMX355.

![Recorded camera conversation and evidence drawer](assets/camera-evidence.jpg)
