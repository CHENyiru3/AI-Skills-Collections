# Choose an example by question

Use these IDs in [the gallery](https://chenyiru3.github.io/Figure_assets/gallery/) or the [copy tool](https://github.com/CHENyiru3/Figure_assets/blob/main/tools/copy_example.py). Use `--source` to take an editable workflow or complete figure into a Python project. A hyphen usually identifies a workflow and an underscore a plot.

## Page layouts and workflows

| Question | Examples |
| --- | --- |
| Which page combines a model and its results? | [Page comparisons](https://chenyiru3.github.io/Figure_assets/gallery/#pages), `gat-page`, `ensemble-page`, `routing-column`, `transport-column`, `adapter-page`, `forecast-page` |
| How should I match marker levels to cell identities? | [One marker](https://chenyiru3.github.io/Figure_assets/gallery/workflows/marker-page.pdf) or [a pair](https://chenyiru3.github.io/Figure_assets/gallery/workflows/marker-column.pdf). In the `markers` series keep the names and totals in `immune-types` or `immune-key` aligned with both maps. |
| How should a manuscript page fit together? | `atlas_panels`, `tissue_panels` or `performance_panels` with `$scientific-figure-polish` |
| How does the workflow fit together? | `field`, `mapping`, `joint`, `mask`, `rna-location` or individual [SVG parts](https://chenyiru3.github.io/Figure_assets/gallery/#assets) |
| What shape should the diagram take? | [Workflow arrangements](https://chenyiru3.github.io/Figure_assets/gallery/#arrangements) group editable examples by shape. Use parallel lanes to compare stages, a fork and join to show separate transformations, or an inset for a detail. |
| How do I arrange my own connections? | [Network](https://chenyiru3.github.io/Figure_assets/gallery/#network) accepts paths or tab-separated edges. Use `->` for data, `~>` for an update, `--` for an association or `⊣` for a bar end. Compare Across, Down and Ring. [Examples](https://github.com/CHENyiru3/Figure_assets/blob/main/references/modeling.md#start-with-a-list-of-paths) |
| How can I change the width of an annotated network? | [Copy linked modules](https://github.com/CHENyiru3/Figure_assets/blob/main/references/modeling.md#rearrange-a-workflow), use **Keep titles** for individual illustration labels, then check omitted labels, scale information and any weight-sharing notes. `[copy 1]` and `[copy 2]` keep repeated objects separate. |
| How do I organize a method overview? | `mask-panels`, `mask-fork`, `parallel-method`, `parallel-column`, `reconstruction-lanes`, `reconstruction-columns`, `residual-detail`, `residual-inset` |

## Model architecture and data flow

| Question | Examples |
| --- | --- |
| How do model inputs, objectives and outputs connect? | [Model guide](https://github.com/CHENyiru3/Figure_assets/blob/main/references/modeling.md), `patch-tokens`, `transformer-stack`, `jepa`, `diffusion-loop`, `retrieval` |
| How does a contrastive model identify a match? | `positive-pair`, `paired-encoders`, `cosine-query`, `cosine-choice`, `contrast-objective`, `contrast_panels`, `contrast_rows` |
| What does the sequence retain? | `cell-to-counts`, `token-choices`, `rank-detail`, `token-lookup`, `tokens-to-cell` |
| Which earlier inputs influence a readout? | `state_unrolled`, `state_trace`, `state_paths`, `state_memory` |
| Which variables repeat and which are observed? | `plate-unrolled`, `plate-nested`, `plate-roles`, `plate-cell`, `plate-factors`, `plate-product` |

## Graphs and networks

| Question | Examples |
| --- | --- |
| Which cells and links make up a tissue graph? | `field-page`, `field-column`, `field`, `field-strip`, `field_degrees`, `field_pairs`. Each edge contributes two degrees and one pair. |
| How can I illustrate graph depth? | `propagate-rule` shows where the original signal returns. `propagate-page` follows eight sites over 16 layers. `propagate-reach` uses the same graph with one unit of input. |
| How can I plot a weight table? | Copy [the edges series](https://chenyiru3.github.io/Figure_assets/gallery/#series/edges) with `python tools/copy_example.py edges ./my_network --series`. Replace `data/edges.csv` in the copy. Start with `edge_table_matrix` to distinguish a measured zero from a missing pair. Use `edge_table_fans`, `edge_table_rank` or `edge_table_balance` for direction, rank or net weight. |
| Can pairs identify a group? | `hypergraph-project` shows what is lost. `hypergraph-page` checks a triangle against the original memberships. `hypergraph-column` fits an 89 mm column. |
| How can a diagram act as an axis label? | `pair_novelty_error` and `pair_novelty_paired` place examples of the split over each data column. `pair_novelty_fit` tracks one observation across splits. |
| How do two workers share a timeline? | `schedule_timeline` for overlap, `schedule_ledger` for exact waits, `schedule_budget` for selection under a time limit. |
| Where should consecutive pairs go? | In `adjacent-steps` and `adjacent-column`, center each pair between its two inputs. Use `adjacent-page` to connect the workflow to a map and a count table. |
| How should I show opposing effects? | `signed-branches` and `signed-channel` show the same signed network at two widths. Use `signed-steps` for alignment by depth or `signed-terms` for individual routes. Check each link against `signed_matrix`. |
| Which network paths matter to this view? | `model_graph`, `weight_matrices`, `attention_heads`, `attention_links`, `hop_fields`, `message_tree`, `graph_panels`, `graph_compact` |
| What changes in a network between two conditions? | `rewire_networks`, `rewire_changes`, `rewire_matrix`, `rewire_cutoff` |
| How do larger networks fit a column? | `bundle_tiles`, `bundle_radial`, `bundle_bridges`, `bundle_totals` |
| Which tests send an item to a given leaf? | `decision_tree`, `decision_regions`, `decision_strip`, `decision_mass` |
| How do different types of node connect? | `relation_graph`, `relation_blocks`, `relation_paths`, `relation_counts` |
| What can change under a fixed transition rule? | `transition_graph`, `transition_matrix`, `transition_flow`, `transition_profiles` |
| How should I compare hard and soft graph pooling? | `coarse-page`, `coarse-column`, `coarse-branches`, `coarse-compact`, `coarse_graph`, `coarse_membership`, `coarse_edge`, `coarse_ledger`. Count within-module weight once. |
| How can I show evidence behind protein associations? | `ppi_network`, `ppi_channels`, `ppi_hub`, `ppi_overlap`. Keep source scores separate from direct-contact evidence. |
| What changes at inference? | `auxiliary-lanes`, `auxiliary-fork`, `feedback-steps`, `feedback-column` |
| How should I show a weighted network? | `module_ring`, `module_matrix`, `module_layers`, `module_flow`, `module_panels`, `module_compact` |
| How do two branches contribute to a gradient? | `pass_forward`, `pass_reverse`, `pass_ledger`, `pass_check` |
| What enters one graph-attention update? | `gat-neighborhood`, `gat-terms`, `gat-heads`, `gat-merge`, `gat-renormalize`, `gat_panels`, `gat_exclusion` |
| Where does one query draw information from? | `spatial_attention`, `attention_profile`, `attention_rollout`, `attention_steps` |
| Which sites or paths make up a region? | `hierarchy_field`, `hierarchy_tree`, `route_maps`, `route_expansion` |

## Training, prediction and evaluation

| Question | Examples |
| --- | --- |
| Which settings lead across folds? | `tuning_grid`, `tuning_curves`, `tuning_ranks`, `tuning_contrast` |
| Who enters each stage of validation? | `sample-units`, `split-units`, `split-overlap`, `fold-table`, `refit-then-test` |
| How do RNA queries read image tiles? | `cross-page`, `cross-column`, `cross-overview`, `cross-links`, `cross_weights`, `cross_allocation`, `cross_vectors`, `cross_components` |
| Which relationships are assumptions? | `dag_graphs`, `dag_correlations`, `dag_distributions`, `dag_slices` |
| Where are two inputs combined? | `dual-readout`, `fusion-order`, `paired-offsets`, `shared_fields`, `regional_offsets` |
| What does a student model learn from a teacher? | `distill-lanes`, `distill-compact`, `distill-mixture`, `distill-losses`, `distill-terms`, `distill-class-b` |
| Which parameters change in a new task? | `task-branches`, `head-values`, `adapter-branch`, `adapter-matrices` |
| How do multiple predictions combine? | `ensemble-branches`, `ensemble-deviations`, `ensemble-items`, `ensemble_outputs`, `ensemble_split`, `ensemble_pairs`, `ensemble_errors` |
| How should a branching network be organized? | `expert-bank`, `expert-grid`, `focus-route`, `adaptation_layers`, `adapter_rank` |
| Which site anchors the comparison? | `fusion_panels`, `fusion_compact` |
| Are prediction intervals reliable? | `prediction_intervals`, `coverage_by_width`, `interval_calibration`, `interval_score` |
| Which dimensions or paths change inside a layer? | `attention-masks`, `mixing-axes`, `gate-paths`, `merge-values`, `pool-shapes`, `norm-order` |
| Where do features change scale? | `convolution`, `unet`, `unet-fold`, `decoder-map`, `tile-mask` |
| Which tiles feed a weighted readout? | `slide-to-tile`, `tile-counts`, `tile-network`, `tile-products`, `tile_panels`, `tile_compact`, `tile_contributions` |
| Which associations and groups should be visible? | `association_graph`, `association_matrix`, `association_arcs`, `ego_network` |
| How do field and solver affect the path? | `vector_field`, `vector_traces`, `integration_paths`, `integration_error` |
| How should I show noise and estimates? | `diffusion`, `diffusion-loop`, `noise_clouds`, `noise_marginals`, `noise_trace`, `noise_errors` |
| How do states evolve over time? | `forecast`, `forecast-loop`, `mean-step`, `field-time`, `mean-trace` |
| Which features add up to a prediction? | `contribution_waterfall`, `contribution_balance`, `attribution_strip`, `attribution_summary` |
| How does the design relate to evaluation? | `grouped_splits`, `ablation_design`, `ablation_changes`, `model_panels`, `model_compact` |

## Single cells, tissues and spatial measurements

| Question | Examples |
| --- | --- |
| How stable is an embedding? | `stability_alignment`, `stability_displacement`, `stability_local`, `stability_scales` |
| Which cells express a marker? | `atlas`, `features`, `marker_heatmap`, `distributions` |
| Which cells and samples contribute? | `batches`, `composition`, `qc_scatter`, `qc_violin` |
| Where does tissue expression change? | `spatial`, `spatial_zoom`, `spatial_contours`, `transect` |
| Are local mixtures or predictions consistent? | `abundance_maps`, `mixture_zoom`, `mixture_strip`, `mixture_glyphs`, `prediction_maps`, `prediction_scatter` |
| What does a transport plan assign? | `coupling_map`, `coupling_matrix`, `transport_interpolation`, `transport_cost` |
| What is nearby or inside a cell? | `niche_graph`, `niche_matrix`, `localization`, `compartments` |
| How far are molecules from a boundary? | `distance_field`, `distance_profiles` |
| How does cell shape change? | `shape_gallery`, `morphometrics` |
| How well do sections or masks agree? | `registration`, `section_links`, `section_agreement`, `alignment_errors`, `segmentation`, `boundary_errors` |

## Comparisons, genomics and proteins

| Question | Examples |
| --- | --- |
| What changes across groups or time? | `bars`, `intervals`, `paired`, `changes`, `trajectory`, `fates` |
| How do clonal fates or expression peaks vary? | `clone_tree`, `clone_fates`, `timecourse`, `timecourse_matrix` |
| How do methods compare? | `benchmark`, `benchmark_matrix`, `agreement`, `bias`, `classification`, `calibration` |
| How do accuracy and resource use change? | `rank_paths`, `mask_scores`, `scaling`, `capacity` |
| Where are protein model scores low? | `protein_model_profile`, `protein_model_domains`, `protein_model_pairs`, `protein_model_recovery` |
| How do features vary across a locus or protein? | `isoforms`, `junctions`, `region_tracks`, `windows`, `protein`, `protein_contacts` |
| Do modalities or labels agree? | `concordance`, `modality_match`, `neighbor_ranks`, `neighbor_overlap`, `confusion`, `annotation_flow` |
| Where do the measured features overlap? | `intersections`, `set_overlap`, `volcano`, `ma_plot` |
| Which measurements support a result? | `enrichment`, `pathway_profiles`, `peptide_matrix`, `protein_abundance` |
| How does translation vary across positions? | `footprints`, `reading_frames` |
