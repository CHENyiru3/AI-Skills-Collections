---
name: figure-assets
description: Compose or adapt Yiru’s computational biology figures from the Figure_assets library. Use for flat editable workflows, neural architectures, network and model evaluation panels, original cell and tissue illustrations, single-cell UMAPs, spatial or subcellular expression, genomics, protein figures and quantitative manuscript plots. Preserve an approved design when polishing existing work.
metadata:
  version: "1.0.0"
---

# Figure Assets

Open the [live gallery](https://chenyiru3.github.io/Figure_assets/gallery/) to preview, edit or download individual figures. For Python examples or offline use, locate the separate [Figure_assets library](https://github.com/CHENyiru3/Figure_assets) by checking for `gallery/index.html` and `tools/copy_example.py`. If needed, unpack the [library ZIP](https://github.com/CHENyiru3/Figure_assets/archive/refs/heads/main.zip) or run `git clone --depth 1 https://github.com/CHENyiru3/Figure_assets.git` in an unused location.

Run the commands below from that library's root. For Matplotlib plots, run `python -m pip install -r requirements.txt` in the project's Python environment. The SVG workflow recipes use the standard library.

## Choose by the question

For an open brief, start with the [20 picks](https://chenyiru3.github.io/Figure_assets/gallery/#picks). Browse the [gallery index](https://github.com/CHENyiru3/Figure_assets/blob/main/gallery/README.md) or use **Compare views** in [the gallery](https://chenyiru3.github.io/Figure_assets/gallery/). Inspect the matching preview and [published panel notes](https://github.com/CHENyiru3/Figure_assets/blob/main/references/README.md) before choosing a layout.

Use the [question index](references/choose.md) for a specific diagram, plot or assembly. Start with one of these routes.

- **New network** — Choose a [workflow arrangement](https://chenyiru3.github.io/Figure_assets/gallery/#arrangements) by the comparison or data flow. Use [Network](https://chenyiru3.github.io/Figure_assets/gallery/#network) for named paths. Keep input order and module identity fixed when comparing Across, Down and Ring.
- **Measured network** — For a directed `source,target,weight` CSV, run `python tools/plot_network.py INPUT.csv OUTPUT_FOLDER`. Check [the four views](https://chenyiru3.github.io/Figure_assets/gallery/#series/edges) for signs, observed zeros and missing values. Use `--view rank --top 20` to limit a long list, including ties.
- **Model and results** — Browse [complete figures](https://chenyiru3.github.io/Figure_assets/gallery/#pages), such as `gat-page` or `ensemble-page`. Use `--source` to copy the page, its artwork and the individual plot scripts. Update example numbers and captions throughout.
- **Biological plots** — Try `atlas` for a cell map, `transect` for spatial gradients, `paired` for repeated measurements or `protein_model_pairs` for pair scores. Choose a plot that preserves the actual sampling unit.
- **Reusable illustration** — Search the [SVG parts](https://chenyiru3.github.io/Figure_assets/gallery/#assets) by structure, tissue or model type. Read the descriptions before substituting a drawing.

## Adapt the example

From the library root, use `python tools/copy_example.py NAME DESTINATION` for the plot and its dependencies or for an editable workflow SVG. Use an empty folder in the target project, for example `python tools/copy_example.py atlas ../my_project/atlas`. Replace the demo with the user’s arrays. Call the drawing functions and pass an explicit project output directory to `style.save(fig, name, directory)`. Bundled data and demo measurements are simulated. Keep them out of reported results. If data are missing, identify what is needed or label the entire mock-up as illustrative.

For a workflow, preserve individual SVG groups, live text and arrows. Start with **Flat** and muted colors unless the author has chosen another style. Prefer one short label per operation. Carry the same shape or color through a transformation and move methods detail to the caption.

For a movable network, select the source, Shift-click the target and use Connect. For a fork, use Horizontal ends or Vertical ends and attach branches at different positions. Group a label with its drawing so both move together. Keep standalone arrows for manual routing. The canvas reopens SVGs saved there. Choose **Python** to export the current edits as one script. The embedded artwork includes any placed images. Keep those data private.

To edit a gallery workflow in Python, run `python tools/copy_example.py mask-panels ../my_project/method --source` with the chosen workflow ID. The new script uses `diagram.py` and local `assets/` files. Positions are center coordinates in millimetres. Connect icons and modules by one-based order and omit free text from the count.

For several related views, check the [series](https://chenyiru3.github.io/Figure_assets/gallery/#series). Use `--series` with the series ID to copy all its sources, or copy a personal shortlist with `python tools/copy_example.py FAVORITES.json DESTINATION --favorites`. One figure usually needs only the matching example.

For a model, compare [matched previews](https://chenyiru3.github.io/Figure_assets/gallery/#modeling), then trace one input to its output and identify training-only paths. Label parameter updates separately from data flow. Check index order, normalization, joins and dimensionality. For a fitted network use the supplied tensors and the actual evaluation split. Read [model layouts](https://github.com/CHENyiru3/Figure_assets/blob/main/references/modeling.md) for worked examples. For print-size comparisons, use the [model guide](https://chenyiru3.github.io/Figure_assets/output/pdf/model-guide.pdf) for architectures and evaluation, the [network guide](https://chenyiru3.github.io/Figure_assets/output/pdf/network-guide.pdf) for paths and graph layouts and the [panel guide](https://chenyiru3.github.io/Figure_assets/output/pdf/panel-guide.pdf) for biological plots.

## Assemble and verify

For a multi-panel layout or an existing figure, use [`$scientific-figure-polish`](https://github.com/CHENyiru3/AI-Skills-Collections/blob/master/skills-market/documents/design/scientific-figure-polish/SKILL.md). Hand over the latest artwork, print width, comparison groups and shared keys.

For [editable workflow panels](https://github.com/CHENyiru3/Figure_assets/blob/main/references/modeling.md#combine-editable-workflow-panels) choose **Add as panel** or use `diagram.place(page, panel, left, top)` with offsets in mm. Keep subgroups with `group=False` when placing an assembled figure. For a [mixed page](https://github.com/CHENyiru3/Figure_assets/blob/main/references/modeling.md#add-a-quantitative-result), place a whole plot with `diagram.svg_panel(path, left, top)` or **Add as panel**. Use **Replace image** to substitute the user’s result. [Editor SVG](https://github.com/CHENyiru3/Figure_assets/blob/main/README.md#edit-a-plot-inside-a-complete-figure) opens the original flat design as groups in a vector editor. Keep the Canvas SVG for further layout changes.

For blank axes, add `--layout` to the copy command on any Panel layouts example. The [worked examples](https://github.com/CHENyiru3/AI-Skills-Collections/blob/master/skills-market/documents/design/scientific-figure-polish/references/figure-assets.md) show how to measure inner frames with `style.frames_mm`.

Use [muted solid fills](https://github.com/CHENyiru3/Figure_assets/blob/main/references/color.md), neutral text and aligned frames. Preserve coordinates, units, paired identities, missing values and the user's category colors. Share a key only where its scale has the same meaning. Inspect the render at its intended width, especially labels, color limits and physical scale bars. Deliver the editable source and artwork. Note any illustrative data or embedded raster layers.
