# Base Docker image
FROM python:3.14.0-slim

# Copy uv binary from official uv image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

# set image prerequisite
# RUN pip install pandas pyarrow numpy matplotlib openpyxl

# set up the working directory
WORKDIR /app

# Adding environement to PATH so at to install packages
ENV PATH="/app/.venv/bin:$PATH"



# copy the dependency files to the container (better layer caching)
COPY "pyproject.toml" "uv.lock" ".python-version" ./
COPY README.md README.md
COPY src/ src/

# install dependencies from lock file ensuring reproducible builds
RUN uv sync --locked

# 1st. source file 2nd. destination
COPY pipeline.py pipeline.py
COPY data/ data/

# define what to do first when the container runs
ENTRYPOINT ["uv", "run", "python", "pipeline.py"]
