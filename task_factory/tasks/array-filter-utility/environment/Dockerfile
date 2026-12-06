FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends build-essential cmake git ca-certificates && rm -rf /var/lib/apt/lists/*
RUN git clone https://github.com/open-source-parsers/jsoncpp.git /workspace \
 && git -C /workspace checkout 93acc7b155048f1a66c43235cc205519f1e7a6ea
WORKDIR /workspace
