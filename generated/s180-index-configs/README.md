# Generated Semantic 180 Index Configurations

These JSON files are generated from `configs/s180/repository_topology_v0_1.json`.

Regenerate from the repository root:

```bash
python tools/s180_index/generate_configs.py
```

Validate without writing:

```bash
python tools/s180_index/generate_configs.py --check
python -m unittest tests.test_s180_index_generator
```

The files are staging configurations. They do not create remote repositories, grant permissions, install toolchains, create credentials, merge to main or deploy services.

The five outputs are:
- `S180-MASTER.json`
- `L.json`
- `Q.json`
- `S.json`
- `M.json`
