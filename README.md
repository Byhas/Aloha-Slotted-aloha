# ALOHA & Slotted ALOHA

![Domain](https://img.shields.io/badge/Domain-Telecommunications-2563EB)
![Topic](https://img.shields.io/badge/Topic-Random%20Access-0F766E)

An educational project for exploring the efficiency of ALOHA and Slotted ALOHA using the number of network users as an input.

## Background

Under the classical Poisson offered-load model, with offered traffic G:

| Protocol | Normalized throughput | Theoretical maximum |
| --- | --- | --- |
| Pure ALOHA | G exp(-2G) | 1/(2e), about 18.4% |
| Slotted ALOHA | G exp(-G) | 1/e, about 36.8% |

These are theoretical reference values, not measured results from this repository.

## Run the simulation

Use Python 3. No third-party packages are required.

```sh
python aloha_simulation.py --load 0.5 --slots 100000 --seed 42
```

The two protocols share a seeded sequence of Poisson arrivals. Throughput is
the number of successful transmissions per packet time. Pure ALOHA loses
packets whose transmission intervals overlap. Slotted ALOHA succeeds in
slots that contain exactly one arrival.

```csv
Protocol,Simulated throughput,Theoretical throughput
Pure ALOHA,0.183500,0.183940
Slotted ALOHA,0.304660,0.303265
```

Change `--load` to compare traffic levels, or increase `--slots` to reduce
sampling variation. The seed fixes the generated arrival sequence.

## Run the tests

```sh
python -m unittest -v test_aloha_simulation
```

The tests check repeatability with a fixed seed and collision handling across slot and measurement-window boundaries.

[Back to portfolio](https://github.com/Byhas)
