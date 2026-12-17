# Measured layouts from Figure Assets

Use the [live gallery](https://chenyiru3.github.io/Figure_assets/gallery/) to inspect the examples. For the Python commands below, use an existing [Figure_assets checkout](https://github.com/CHENyiru3/Figure_assets) or unpack the [library ZIP](https://github.com/CHENyiru3/Figure_assets/archive/refs/heads/main.zip). Run the copy commands from the library root. For plots, run `python -m pip install -r requirements.txt` in your project environment. Adapt the destinations to your project.

Decide which views belong together before measuring. A projection and six trend charts can have different sizes. The six trend charts should match one another.

For a model, use [workflow arrangements](https://chenyiru3.github.io/Figure_assets/gallery/#arrangements) to choose between a single row, parallel paths or an overview with detail. Match corresponding stages across paths before aligning them with the data panels below.

## Examples at 183 mm print width

| Gallery example | What to align | Measured inner geometry |
| --- | --- | --- |
| [Atlas with an illustrated key](https://chenyiru3.github.io/Figure_assets/gallery/workflows/marker-page.pdf) | The same seven cell labels on the annotated map, the key and the fraction table | Two 89 mm panels with a 5 mm gap. Each UMAP window is 38 mm square. Keep both origins and limits matched. |
| [Atlas figure](https://chenyiru3.github.io/Figure_assets/gallery/plots/atlas_panels.png) | One identity map and four gene maps. Each gene has one curve plot beneath it | Five 38.5 mm squares. The four lower columns have 3 mm gutters and 38.5 × 21 mm profile axes. |
| [Tissue figure](https://chenyiru3.github.io/Figure_assets/gallery/plots/tissue_panels.png) | Each marker map with a separate strip profile | The top and bottom frames share 36.5 mm widths. The bottom row is 24 mm tall. |
| [Network and weights](https://chenyiru3.github.io/Figure_assets/gallery/plots/model_panels.png) | Hidden nodes alongside matching rows and test readouts beneath | Four hidden centers at 15, 24, 33 and 42 mm from the top. The four lower 33 mm squares begin at x = 11.5, 57, 102.5 and 148 mm. |
| [Four network views](https://chenyiru3.github.io/Figure_assets/gallery/plots/module_panels.png) | Ring and matrix above staged graph and flow bands | The upper pair uses 89 mm squares. Both lower frames are 89 × 64 mm. The gutter is 5 mm. |
| [Slide model](https://chenyiru3.github.io/Figure_assets/gallery/plots/tile_panels.png) | The same four tile positions in each window and equal-size tables at right | The two square columns start at 8.5 and 53.5 mm. Each square measures 30 mm per side. Both 85 × 30 mm tables start at x = 96 mm. |
| [Attention maps](https://chenyiru3.github.io/Figure_assets/gallery/plots/attention_heads.png) and [links](https://chenyiru3.github.io/Figure_assets/gallery/plots/attention_links.png) | Each selected query row with its outgoing links | The four 35 mm squares begin at 10, 52, 94 and 136 mm. For query D, both centers are at y = 22.3125 mm. |
| [Four method panels](https://chenyiru3.github.io/Figure_assets/gallery/workflows/mask-panels.svg) | A two-input method split into masking, encoding, prediction and mask counts | The two 89 mm columns start at 0 and 94 mm. The panel rows start at 0 and 63 mm. Each column has centers at 14.5, 44.5 and 74.5 mm relative to its left edge. |
| [Graph attention](https://chenyiru3.github.io/Figure_assets/gallery/plots/gat_panels.png) | Two weight patterns and their weighted values | Keep both graph frames at 40 × 40 mm. Move the entire 85 × 47 mm product table below them in the [89 mm version](https://chenyiru3.github.io/Figure_assets/gallery/plots/gat_compact.png). |
| [Graph calculation](https://chenyiru3.github.io/Figure_assets/gallery/plots/graph_panels.png) | Receiver ID, incoming dots, count, mean and arrow tail in one column | Centers at 25, 33, 41, 49 and 57 mm relative to the 85 × 82.5 mm matrix. The 65 × 39 mm map retains its scale. |
| [Receptive fields](https://chenyiru3.github.io/Figure_assets/gallery/plots/hop_fields.png) | Cell locations and the query through successive updates | Three 58 × 40 mm frames at x = 2, 62.5 and 123 mm. Each starts 7 mm from the top. |
| [Model evaluation](https://chenyiru3.github.io/Figure_assets/gallery/plots/performance_panels.png) | Four performance measures and one shared model key | Four 33 mm squares beginning at 12, 57, 102 and 147 mm. The panel tags and headings share the 4.5 mm baseline. |
| [Benchmark](https://chenyiru3.github.io/Figure_assets/gallery/plots/benchmark.png) | Method order and axis sizes across three metrics | Three 48 × 42 mm frames at a 53 mm pitch with 5 mm gutters. |
| [Trajectory](https://chenyiru3.github.io/Figure_assets/gallery/plots/trajectory.png) | Six marker curves in two rows of three | 30 × 20.50 mm. The columns begin at 77, 113.5 and 150 mm. The two rows begin at 8 and 37 mm. |
| [Tissue](https://chenyiru3.github.io/Figure_assets/gallery/plots/spatial.png) | One annotation and three marker maps | Four 43.50 × 29.18 mm viewports with a 45 mm center pitch. The visible regions occupy different areas inside those frames. |
| [Batch coverage](https://chenyiru3.github.io/Figure_assets/gallery/plots/batches.png) | One pooled map and three batch views | Four 40 × 40 mm frames. The larger gap after the first separates the pooled view from individual batches. |
| [Transcript models](https://chenyiru3.github.io/Figure_assets/gallery/plots/isoforms.png) | Transcript rows and three quantitative summaries | The models and bars share a 32 mm height. Each sample has a 20 mm wide plotting frame. |

Use the [gallery](https://github.com/CHENyiru3/Figure_assets/blob/main/gallery/README.md) to find the script and input files. These measurements describe the example exports. They can change with new aspect ratios or a different print width.

## Reflow a model figure

The [one-column example](https://chenyiru3.github.io/Figure_assets/gallery/plots/model_compact.png) retains the 84 × 45 mm network and all four 33 mm diagnostic panels. The lower frames move into a two-by-two arrangement. Compare the selected checkpoint, test records, axis limits, arrow directions and sign key in the two versions. For a sparse graph, check each nonzero link against the original matrix. A repeated node in an unrolled graph can represent several paths from one input. See [modeling examples](https://github.com/CHENyiru3/Figure_assets/blob/main/references/modeling.md).

The [graph reflow](https://chenyiru3.github.io/Figure_assets/gallery/plots/graph_compact.png) stacks the map, calculation and contribution summary at 89 × 170 mm. The wide version places the summary below the map. All 13 source IDs and 26 incoming paths stay legible at the same text size. Compare both examples in the [model guide](https://chenyiru3.github.io/Figure_assets/output/pdf/model-guide.pdf) and gallery.

The [tile reflow](https://chenyiru3.github.io/Figure_assets/gallery/plots/tile_compact.png) retains every panel of the 183 mm figure and moves the two tables to separate rows. The [compact network](https://chenyiru3.github.io/Figure_assets/gallery/plots/module_compact.png) takes a different approach. It keeps one of the four original views, then adds a breakdown at B2. Choose the first when every panel supports the claim, or the second when the question concerns one junction.

## Measure the actual frames

For a new composition, **Panel layouts → Use layout** opens a blank sheet with guides in the [gallery](https://chenyiru3.github.io/Figure_assets/gallery/). Use + or drop equally cropped maps into the frames. A placed image keeps its shape. Whitespace, tick labels and titles inside an image count toward its size. Check its actual data edges separately. Page resizing removes the guides.

For an editable diagram, use `python tools/copy_example.py mask-panels ../my_project/method --source`. The [two-row example](https://github.com/CHENyiru3/Figure_assets/blob/main/references/modeling.md#combine-editable-workflow-panels) shows how to position a connected group at a measured offset and preserve its arrows in Python. Use the canvas **Add as panel** option for the same operation by hand.

For measured axes without demo data, run `python tools/copy_example.py trajectory ../my_project/layout --layout` from the repository root. Import `layout` from `trajectory_layout` in the project. Its first axis is the embedding and the remaining six are trends. The numbered preview follows this order. The full example below has separate axes for keys.

The [drawing helpers](https://github.com/CHENyiru3/Figure_assets/blob/main/examples/style.py) place axes from the upper left in millimetres. Measure **after drawing**, because equal data scaling can shrink a map inside its allocated space. For a worked example with simulated data, run `python tools/copy_example.py trajectory ../my_project/trends`. Run the following in `../my_project/trends` to measure the six trend axes.

```python
import numpy as np
import style
import trajectory
from data.lineage import lineage

xy, time, paths, _, scores, fates, genes = lineage()
fig = trajectory.plot(xy, time, paths, scores, genes, order=fates)
frames = np.array(style.frames_mm(fig, fig.axes[2:8]))
print(frames.round(2))  # left, top, width, height
print(np.ptp(frames[:, 2:], axis=0).round(3))  # width and height spreads in mm
```

Choose the comparable axes explicitly for each figure. Exclude color keys and placeholder axes. For a final PDF, verify that the intended page dimensions survived export and that any source layers still share their registration.

## What to preserve

- Use the existing panel-tag size and lowercase letters. Keep gene symbols, accessions, sample IDs and conditions unchanged. Use shared heading baselines and compact title gaps.
- At the included template widths, typical sizes are 8 pt for panel tags, 7 pt for headings and 6–6.5 pt for most labels. Adapt to the target print size. Preserve the author's hierarchy when editing existing work.
- Use neutral gray or black for ordinary headings and numbers. Retain meaningful category and intensity colors. A shared key requires a common scale and transformation.
- For registered maps, keep physical aspect, coordinate limits, orientation, markers and scale bars together. For networks, preserve nodes, weights, directions and loops. For 3D views, include the complete projection.
- Keep shared captions near the relevant panels. Remove repeated labels only where the remaining labels identify every row and column. Compare both internal spacing and the total page area with the original.
