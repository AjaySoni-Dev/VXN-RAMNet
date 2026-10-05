# Reproducible environments

`core-dev.lock` pins the core and development dependencies. `vision-ui.lock` also pins TensorFlow, Keras and Streamlit. Both were resolved from this release's pyproject with Python 3.11 as the compatibility floor. The supported interpreters are Python 3.11 and 3.12.

```bash
python -m pip install -r requirements/core-dev.lock
python -m pip install --no-deps -e .
```

For the optional real encoder and local UI, use `requirements/vision-ui.lock` instead. Installation and first ImageNet resolution need network access. A configured local weight file avoids weight resolution during inference. Model files are not included in this repository.

Exact installed versions and runtime/source identities accompany the executed evidence. Locks do not guarantee identical wall times, BLAS threading, codec behavior or floating-point execution on other hardware. CI checks core compatibility on 3.11/3.12; optional inference is tested separately.
