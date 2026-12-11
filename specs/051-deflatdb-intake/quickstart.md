# Quickstart

`just deflatdb genera --rank 3 --determinant 10` reads manifest only. To access rows, use `just deflatdb fetch` or pass `--source /path/to/DefLatDB/data/main`.

```sh
label='3.3.10.10.I[{1}^{-2}{2}^{1}]_{3}{5}^{-1}'
just deflatdb member "$label" 2
just deflatdb materialize "$label" 2
just deflatdb lookup --gram '[["-3/2",0,0],[0,"-3/2",0],[0,0,-15]]'
just deflatdb benchmark "$label"
just deflatdb exact-join
just deflatdb verify-source
just test-file tests/source_intake/test_deflatdb.py
```

The rank-three genus has two classes, orders 8 and 16, mass 3/16. Benchmark reads the owner computations, not the archived answers. Use a complete authoritative checkout for mutating commands; selective source rows do not receive permanent tags until materialized.
