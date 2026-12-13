> Modified by Skilling, 2026-12-13: replaced curl-to-bash, sudo, and unpinned pip install with user-run prerequisites. Original: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/bio-research/skills/nextflow-development

# Installation

## Contents
- [Quick install](#quick-install)
- [Docker setup](#docker-setup)
- [Singularity setup (HPC)](#singularity-setup-hpc)
- [nf-core tools (optional)](#nf-core-tools-optional)
- [Verify installation](#verify-installation)
- [Common issues](#common-issues)

## Quick install (user-run prerequisites)

Install Nextflow as a user prerequisite via Conda/Bioconda or download and verify the release binary from https://www.nextflow.io/docs/latest/install.html (do not pipe remote scripts directly to a shell):

```bash
# Example via Conda/Bioconda (pinned or from your environment):
conda install -c bioconda nextflow

# Verify
nextflow -version
java -version  # Requires 11+
```

## Docker setup

### Linux (user/admin prerequisite)
Install Docker Engine using your distribution's official documentation (https://docs.docker.com/engine/install/) and have your system administrator enable the Docker service and grant your user access (or use rootless Docker).

### macOS
Download Docker Desktop: https://docker.com/products/docker-desktop

### Verify
```bash
docker run hello-world
```

## Singularity setup (HPC)

Install Singularity/Apptainer via your HPC module system, OS package manager (as a user/admin prerequisite), or Conda:

```bash
# Via conda
conda install -c conda-forge singularity
```

### Configure cache
```bash
export NXF_SINGULARITY_CACHEDIR="$HOME/.singularity/cache"
mkdir -p $NXF_SINGULARITY_CACHEDIR
echo 'export NXF_SINGULARITY_CACHEDIR="$HOME/.singularity/cache"' >> ~/.bashrc
```

## nf-core tools (optional, user-run prerequisite)

Install `nf-core` in a dedicated virtual environment or Conda environment with a pinned version, e.g.:
```bash
pip install nf-core==2.14.1
```

Useful commands:
```bash
nf-core list                    # Available pipelines
nf-core launch rnaseq           # Interactive parameter selection
nf-core download rnaseq -r 3.14.0  # Download for offline use
```

## Verify installation

```bash
nextflow run nf-core/demo -profile test,docker --outdir test_demo
ls test_demo/
```

## Common issues

**Java version wrong:**
```bash
export JAVA_HOME=/path/to/java11
```

**Docker permission denied:**
Ensure your user is in the `docker` group (or using rootless Docker) per your system administrator or https://docs.docker.com/engine/install/linux-postinstall/, then log out and back in.

**Nextflow not found:**
```bash
echo 'export PATH="$HOME/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```
