# Analog SPICE SFT

**10,500 training examples for writing and repairing analog and mixed-signal SPICE netlists.**

| Circuit category | Examples of circuits in the corpus |
| --- | --- |
| Power and references | LDO regulators, bandgap and bias references, switched-capacitor power circuits |
| Amplification and filtering | Operational amplifiers, transimpedance and differential amplifiers, active filters |
| RF, timing, and high-speed circuits | LNAs, oscillators and VCOs, clock dividers and clock drivers |
| Sampling and switched-capacitor signal circuits | Sample-and-hold, bootstrap switches, multiplexers |
| Data conversion | SAR, flash and delta-sigma ADC circuits; switched-resistor, capacitor and current-steering DAC circuits, plus converter building blocks |

There are **5,141 design** examples (write a netlist from a specification) and
**5,359 repair** examples (revise a draft given a fault or diagnostic).
These are training records, not silicon results or independent designs. The largest
group has 10,078 records descended from 39 seed circuits. Family labels describe
circuit families or capabilities and are not a count of independent topologies.
Qualification conditions vary by source; inclusion does not imply a pass at all
process, voltage, temperature, or mismatch conditions.

## Files

- `data/train-*.jsonl.gz`: UTF-8 JSON lines in frozen training order.
- `manifest.json`: counts, per-file SHA-256, and source identifiers.
- [Sources and licenses](SOURCES.md): pinned author sources, modifications, and license files.
- `verify.py`: run `python verify.py` to verify files and record counts (no dependencies).

Every record has an `id`, `family`, `parent_group`, `task_kind`, `prompt`,
`target`, `ce_weight`, `source_id` and `license`. Use `prompt` as the input
and `target` as the expected SPICE response. Group by `parent_group` or
original circuit on any new split instead of randomly mixing sibling variants.

The release carries training rows only. Model weights, simulator models, private
run logs, and evaluation output files are not included.
