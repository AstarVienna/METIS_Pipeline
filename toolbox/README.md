# METIS Pipeline
METIS pipe line is the data reduction software for ELT early science instrument of Mid-IR imager and spectrograph.

## Manual Installation

See [`README.md`](../metisp) for manual installation of the pipeline.

## Installation via UV

Clone the installation script and run it

```
git clone https://github.com/eiseleb47/metis-meta-package.git
cd metis-meta-package/
./bootstrap.sh
```

select `y` to install the pipeline and optionally select to run some simulations for simulated data. Then run use the UV run command to execute pipeline commands...

```
uv run --env-file .env pyesorex --recipes
uv run --env-file .env edps -P 4444 -s
```

## Installation via Docker

Follow the installation instructions for [Docker Engine](https://docs.docker.com/engine/install/)


Clone the git repo

```
git clone https://github.com/AstarVienna/METIS_Pipeline.git
```

Build the image

```
cd METIS_Pipeline/toolbox/
docker build -t metispipeline .
```

Run the image

```
docker run -ti --net=host metispipeline
```


List all images and containers

```
docker image list
docker container list
```

Delete image or container

```
docker container rm <nameofcontainer>
docker image rm metispipeline
```

## Running the pipeline

While inside the docker image

```
pyesorex --recipes 
pyesorex metis_det_lingain "${SOF_DIR}/metis_det_lingain.lm.sof"
edps -s
edps -w metis.metis_lm_img_wkf -i $SOF_DATA -c
edps -w metis.metis_lm_img_wkf -i $SOF_DATA
```

## Installation via METIS Test Runner, with GUI

follow the instructions [here](https://github.com/AstarVienna/MTR)

## Rerunning EDPS from scratch

`edps_rerun.py` stops the EDPS server, deletes everything EDPS wrote (the job database and
the instrument directories in the `base_dir` of `~/.edps/application.properties`), runs a
workflow again and summarises which jobs have products.

```
./edps_rerun.py -n          # dry run: show what would be stopped, deleted and run
./edps_rerun.py             # asks before deleting; runs on the default input
./edps_rerun.py -i remote   # another input: a name from the configuration, or any directory
```

It refuses to delete anything unless the directory contains only what EDPS creates, and never
touches a home directory, the pipeline checkout, the recipes or the input data. Products that
pyesorex moves to `PYESOREX_OUTPUT_DIR` are deleted too if that is a directory directly inside
`base_dir` holding nothing but files; anywhere else they are left alone. The rules are tested
in `test_edps_rerun.py` (`./edps_rerun.py --self-test`).

Nothing is built in: code, tools, recipes and products are located through `PYTHONPATH`,
`VIRTUAL_ENV`, `PYESOREX_PLUGIN_DIR` and `PYESOREX_OUTPUT_DIR`, as the ESO tools do, and the
input directories (any number, by name), the workflow and the instrument names come from
`~/.config/edps-rerun.toml` (see `config/edps-rerun.example.toml`). Needs Python 3.11 or newer and nothing else.
