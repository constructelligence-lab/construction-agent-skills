# Exterior render prompt template

Most generators weight the start of a prompt most heavily, so the order is: what kind of image, what
building, what materials, then camera, light and context. Fill each slot; delete the ones you do not need.

```text
Photorealistic architectural photograph of [building type], [storeys] storeys, [overall form].
Façade: [primary cladding with colour and texture], [secondary material], [glazing: proportion, frame
colour, reflections].
Roof: [roof form and material].
View: [camera position], [eye level / raised / aerial], [lens] mm, level verticals, framed to show [focus].
Light: [time of day], [weather], [season], [light direction and quality].
Context: [street, neighbours, landscape], [paving], [trees and planting].
People: [activity level], natural poses, not looking at the camera.
Style: architectural photography, natural colour, deep depth of field, [aspect ratio].
```

**Negative prompt, or "avoid" list**

```text
text, watermark, signage, logos, distorted geometry, curved verticals, extra windows, floating
elements, impossible cantilevers, melted railings, duplicated people, cartoon, illustration, CGI look,
oversaturated sky, HDR halos, tilt-shift blur
```

## Adapting to the tool

| Tool | What changes |
| --- | --- |
| Midjourney | Keep it as phrases. Add `--ar 3:2` (or 16:9), `--style raw` for less stylisation; use `--no` for the avoid list; put a reference image URL first and raise `--iw` to follow it more closely |
| Stable Diffusion / SDXL / Flux in ComfyUI | Put the avoid list in the negative prompt. Use ControlNet (depth, canny or lineart) from a massing screenshot to lock geometry |
| DALL-E / ChatGPT image / Gemini | Write in full sentences. State "the vertical lines of the building are perfectly vertical". There is no separate negative prompt, so end with "Do not include ..." |
| Image-to-image from a screenshot | Describe only materials, light and context: the geometry comes from the image. Keep the strength low enough that windows do not move |
