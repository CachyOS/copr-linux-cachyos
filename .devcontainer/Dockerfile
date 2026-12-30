FROM fedora:latest

RUN dnf install -y \
        dnf-plugins-core \
        gcc \
        gcc-c++ \
        git \
        make \
        python3 \
        rpm-build \
        rpmdevtools \
        rpmlint \
        sudo \
    && dnf clean all \
    && useradd --create-home --shell /bin/bash vscode \
    && echo 'vscode ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/vscode \
    && chmod 0440 /etc/sudoers.d/vscode

USER vscode
