FROM python:3.14.8-slim-trixie

RUN mkdir /code

RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
    --mount=type=cache,target=/var/lib/apt/lists,sharing=locked \
        apt-get -qq update \
        && apt-get -qq install -y --no-install-recommends \
            build-essential \
            netcat-traditional

COPY requirements.txt /tmp/requirements.txt
RUN pip3 install -qr /tmp/requirements.txt
