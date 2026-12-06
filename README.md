<div align="center">
  <img src="https://github.com/CachyOS/calamares-config/blob/grub-3.2/etc/calamares/branding/cachyos/logo.png" width="64" alt="CachyOS logo"></img>
  <br/>
  <h1 align="center">CachyOS COPR Repository for Fedora</h1>
  <p align="center">Goodies from CachyOS ported to Fedora.</p>
</div>

This repository is maintained by [@andersrh](https://github.com/andersrh), [@TrixieUA](https://github.com/TrixieUA) and [@mikaeldui](https://github.com/mikaeldui).

- [Kernels](#-kernels)
  - [Features](#-features)
  - [Installation Instructions](#%EF%B8%8F-installation-instructions)
    - [Default Kernel](#default-kernel)
- [Addons](#-addons)
  - [CachyOS-Settings](#cachyos-settings)
  - [scx-scheds](#scx-scheds)
  - [scx-manager](#scx-manager)
  - [ananicy-cpp](#ananicy-cpp)

# 🐧 Kernels

We offer a variety of CachyOS kernels ported to Fedora:
- `kernel-cachyos` - 1000 Hz kernel with BORE scheduler
- `kernel-cachyos-lts` - LTS kernel with BORE scheduler
- `kernel-cachyos-rt` - Real-time kernel with BORE scheduler
- `kernel-cachyos-server` - 300 Hz kernel with default EEVDF scheduler

For Fedora Workstation and Silverblue we recommend `kernel-cachyos` and for Fedora Server, Cloud and CoreOS we recommend `kernel-cachyos-server`. The LTS and Real-time kernels are for special use cases (think embedded systems) and are not recommended unless your application requires them.

## 📢 Announcement 2026/02/23
**We have removed the support for prebuilt Nvidia drivers with the kernels.**
The reason for this decision is a mismatch of release schedules between RPMFusion, Fedora and CachyOS. Following this decision we advise users to switch to either RPMFusion or Negativo17's Nvidia drivers.

## 🌟 Features
- Choose between `GCC` and `LLVM-ThinLTO`
- Optimized for `x86-64v3` CPUs for `kernel-cachyos` and `x86-64v2` for `kernel-cachyos-server`.
- For `kernel-cachyos-lts`, `EPEL 10` target has `x86-64v3` optimization, other targets have `x86-64v2`.
- BORE scheduler with sched-ext support (excl. `kernel-cachyos-server`, sched-ext support only for `kernel-cachyos`)
- AMD P-State Preferred Core, AMD CPB Switch and upstream `amd-pstate` enchancements (exclusive to `kernel-cachyos`)
- Cachy Sauce - Provides tweaks for the scheduler and other settings
- Latest & improved ZSTD patchset
- Improved BFQ Scheduler
- BBRv3 tcp_congestion_control
- v4l2loopback modules as default included
- Cherry picked patches from Clear Linux
- Backported patches from `linux-next`
- OpenRGB and ACS Override support
- NTSync patched and integrated into the kernel (exclusive to `kernel-cachyos`)

## ⬇️ Installation Instructions
Make sure your CPU supports the higher target `x86-64` architectures. You need minimum `x86-64-v3` for all kernels, except `kernel-cachyos-lts` and `kernel-cachyos-server` that only require `x86-64-v2`.
```bash
/lib64/ld-linux-x86-64.so.2 --help | grep "(supported, searched)"
```

Next, enable the COPR repository hosting the kernels.
```bash
sudo dnf copr enable bieszczaders/kernel-cachyos # For GCC built kernels
# or
sudo dnf copr enable bieszczaders/kernel-cachyos-lto # For LLVM-ThinLTO build kernels
```

Now you can install the kernels
```bash
sudo dnf install kernel-cachyos kernel-cachyos-devel-matched # For GCC built kernels
# or
sudo dnf install kernel-cachyos-lto kernel-cachyos-lto-devel-matched # For LLVM-ThinLTO built kernels

## LTS Kernel
sudo dnf install kernel-cachyos-lts kernel-cachyos-lts-devel-matched
# or
sudo dnf install kernel-cachyos-lts-lto kernel-cachyos-lts-lto-devel-matched

## Real-time Kernel
sudo dnf install kernel-cachyos-rt kernel-cachyos-rt-devel-matched

## Server Kernel
sudo dnf install kernel-cachyos-server kernel-cachyos-server-devel-matched
```

🚨 Lastly if you use SELinux, you need to enable the necessary policy to be able to load kernel modules.
```bash
sudo setsebool -P domain_kernel_load_modules on
```

### Fedora Silverblue
```bash
# Allow unsigned kernels
sudo mokutil --disable-validation

cd /etc/yum.repos.d/

# Add COPR Repo
sudo curl -o /etc/pki/rpm-gpg/COPR-RPM-SIG-bieszczaders-kernel-cachyos "https://download.copr.fedorainfracloud.org/results/bieszczaders/kernel-cachyos/pubkey.gpg"
sudo wget https://copr.fedorainfracloud.org/coprs/bieszczaders/kernel-cachyos/repo/fedora-$(rpm -E %fedora)/bieszczaders-kernel-cachyos-fedora-$(rpm -E %fedora).repo
sudo sed -i 's|^gpgkey=.*|gpgkey=file:///etc/pki/rpm-gpg/COPR-RPM-SIG-bieszczaders-kernel-cachyos|' bieszczaders-kernel-cachyos-fedora-$(rpm -E %fedora).repo
# or LTO
sudo curl -o /etc/pki/rpm-gpg/COPR-RPM-SIG-bieszczaders-kernel-cachyos-lto "https://download.copr.fedorainfracloud.org/results/bieszczaders/kernel-cachyos-lto/pubkey.gpg"
sudo wget https://copr.fedorainfracloud.org/coprs/bieszczaders/kernel-cachyos-lto/repo/fedora-$(rpm -E %fedora)/bieszczaders-kernel-cachyos-lto-fedora-$(rpm -E %fedora).repo
sudo sed -i 's|^gpgkey=.*|gpgkey=file:///etc/pki/rpm-gpg/COPR-RPM-SIG-bieszczaders-kernel-cachyos-lto|' bieszczaders-kernel-cachyos-lto-fedora-$(rpm -E %fedora).repo

sudo rpm-ostree override remove kernel kernel-core kernel-modules kernel-modules-core kernel-modules-extra --install kernel-cachyos
# or LTO
sudo rpm-ostree override remove kernel kernel-core kernel-modules kernel-modules-core kernel-modules-extra --install kernel-cachyos

sudo systemctl reboot
```

#### Bluefin
If you're using Bluefin then the `rpm-ostree` command is slightly different:
```bash
sudo rpm-ostree override remove kernel kernel-core kernel-modules kernel-modules-core kernel-modules-extra kernel-devel-matched kmod-v4l2loopback v4l2loopback --install kernel-cachyos
# or LTO
sudo rpm-ostree override remove kernel kernel-core kernel-modules kernel-modules-core kernel-modules-extra kernel-devel-matched kmod-v4l2loopback v4l2loopback --install kernel-cachyos-lto
```

### Default Kernel
By default Fedora will use the kernel that was most recently updated by `dnf` which will lead to inconsistent behaviour if you have multiple kernels installed, but we can tell Fedora to always boot with the latest CachyOS kernel by running a command after all kernel updates.

```sh
# Install the DNF5 actions plugin
sudo dnf install libdnf5-plugin-actions

# Create the actions directory
sudo mkdir -p /etc/dnf/libdnf5-plugins/actions.d

# Create the post_transaction action for kernel* packages
sudo tee /etc/dnf/libdnf5-plugins/actions.d/cachy-default.actions << 'EOF'
# After installing any kernel* package, set the latest CachyOS kernel as the default boot entry
post_transaction:kernel*:in::/usr/bin/sh -c /usr/bin/grubby\ --set-default=/boot/$(ls\ /boot\ |\ grep\ vmlinuz.*cachy\ |\ sort\ -V\ |\ tail\ -1)
EOF
```

The next time any installed kernel (e.g. the official Fedora kernel) gets an update, the system will change default kernel back to the latest CachyOS kernel. This way you can keep the official kernel as a backup in case an update goes wrong and you need to temporarily switch to the official kernel.

# 🧩 Addons
We provide a few addons that supplement the kernel packages and system.
- [CachyOS-Settings](https://github.com/CachyOS/CachyOS-Settings) - Settings used in CachyOS (includes modprobe config, udev rules, etc) packaged for Fedora.
- [scx-scheds](https://github.com/sched-ext/scx) - sched-ext schedulers. Provides both `scx-scheds` releases and `scx-scheds-git` package.
- [scx-manager](https://github.com/CachyOS/scx-manager/) - Simple GUI for managing sched-ext schedulers via scx_loader.
- [ananicy-cpp](https://gitlab.com/ananicy-cpp/ananicy-cpp/) & [cachyos-ananicy-rules](https://github.com/CachyOS/ananicy-rules) - Auto nice daemon with rules support.

## ⬇️ Installation instructions
First, enable the COPR repository hosting addon packages.
```bash
sudo dnf copr enable bieszczaders/kernel-cachyos-addons
```

Now you can install the addon packages.

### CachyOS-Settings
```bash
sudo dnf do --action=remove zram-generator-defaults systemd-oomd-defaults \
            --action=install cachyos-settings
sudo dracut -f
```

### scx-scheds and scx-tools
```bash
sudo dnf install scx-scheds scx-tools
```
or -git packages
```bash
sudo dnf install scx-scheds-git scx-tools-git

```
**For Fedora Silverblue / Kinoite:**

```bash
sudo rpm-ostree install scx-scheds scx-tools
sudo systemctl reboot
```
or -git packages
```bash
sudo rpm-ostree install scx-scheds-git scx-tools-git
sudo systemctl reboot
```

You can use [scxctl](https://github.com/sched-ext/scx-loader/blob/main/crates/scxctl/README.md) to start/change the scheduler with profiles/custom flags.

📖 Usage guide available in the [CachyOS wiki](https://wiki.cachyos.org/configuration/sched-ext/).

Starting with version 1.0.18, scx_loader and scxctl have been moved to a separate repository. Remember to install `scx-tools` if you plan to continue using these tools! 

### scx-manager

```
sudo dnf install scx-manager
```

### ananicy-cpp

> [After further development of the sched-ext schedulers, ananicy-cpp is usually okay to be used alongside them. However, if you experience any stalls or instability, consider disabling it as a troubleshooting step.](https://wiki.cachyos.org/configuration/sched-ext/#ananicy-cpp--sched-ext)

```bash
sudo dnf install ananicy-cpp
sudo systemctl enable --now ananicy-cpp
```
