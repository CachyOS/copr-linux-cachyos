FROM fedora:latest

RUN dnf install -y \
        bash \
        ca-certificates \
        curl \
        dnf-plugins-core \
        gcc \
        gcc-c++ \
        gh \
        git \
        glibc \
        gzip \
        libgcc \
        libstdc++ \
        make \
        openssh-clients \
        openssl \
        '*/libssl.so.3' \
        procps-ng \
        python3 \
        rpm-build \
        rpmdevtools \
        rpmlint \
        sudo \
        tar \
    && dnf clean all \
    && useradd --create-home --shell /bin/bash vscode \
    && echo 'vscode ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/vscode \
    && chmod 0440 /etc/sudoers.d/vscode

USER vscode
