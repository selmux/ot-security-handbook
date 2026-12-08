# Scripts

## `gen_synthetic.py`

| Item | Description |
|---|---|
| Purpose | Generate the three **synthetic** educational captures used by the handbook: `water_plant_modbus_synthetic.pcap`, `iec104_synthetic.pcap` and `mqtt_synthetic.pcap` |
| Dependencies | Python 3 (tested with 3.13), Scapy (tested with 2.8.0); see `requirements.txt` |
| Installation | `pip install -r scripts/requirements.txt` (a virtual environment is recommended) |
| Usage | `python3 scripts/gen_synthetic.py [output_dir]` (default: current directory) |
| Output | Three `.pcap` files in the output directory |
| Reproducibility | The script uses a fixed random seed and a fixed start time (2026-01-01 08:00:00 UTC). On 2026-12-08 its output matched the files in `pcaps/synthetic/` byte for byte (same SHA-256). |

### Safety considerations

- The script only **writes files**. It does not send any packet on a network.
- Do not replay the generated captures onto a real industrial network (for example with `tcpreplay`). They contain Modbus write commands and an IEC 104 control command.
- The captures are synthetic; do not present them as real-world captures.

### Verify a regeneration

```bash
python3 scripts/gen_synthetic.py /tmp/regen
sha256sum /tmp/regen/*.pcap pcaps/synthetic/*.pcap
```

The previous (v1.1) version of this script also wrote a `goose_synthetic.pcap`. That capture was malformed, so the GOOSE part has been removed in v1.2.
