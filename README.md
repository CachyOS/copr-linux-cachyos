<div align="center">
  <img src="https://raw.githubusercontent.com/CachyOS/calamares-config/grub-3.2/etc/calamares/branding/cachyos/logo.png" width="64" alt="CachyOS logo">
  <h1>🚀 CachyOS COPR Repository for Fedora 🐧</h1>
  <p>✨ All the tasty goodies from CachyOS, lovingly ported to Fedora for Kingston KC3000 nvme drives ✨</p>
</div>

💙 Maintained with love by [@andersrh](https://github.com/andersrh), [@TrixieUA](https://github.com/TrixieUA) and [@mikaeldui](https://github.com/mikaeldui). 🙌

> [!IMPORTANT]
> 📣 **Announcement 2026/02/23: prebuilt Nvidia drivers are no longer shipped with the kernels.**
> The release schedules of RPM Fusion, Fedora and CachyOS sadly do not line up. 😢 No worries though! Please switch to the Nvidia drivers from [RPM Fusion](https://rpmfusion.org/) or [Negativo17](https://negativo17.org/) and you'll be good to go. 💚

## 🧭 Contents

- 🚀 [Quick start](#-quick-start)
- 🐧 [Kernels](#-kernels)
  - ✨ [Features](#-features)
  - 📦 [Installation](#-installation)
    - 🔍 [Check CPU support](#-check-cpu-support)
    - 🎩 [Fedora (dnf)](#-fedora-dnf)
    - 💠 [Fedora Atomic Desktops](#-fedora-atomic-desktops)
    - 🥇 [Make CachyOS the default kernel](#-make-cachyos-the-default-kernel)
    - 🧹 [Uninstalling](#-uninstalling)
- 🧩 [Addons](#-addons)
  - 🔧 [CachyOS-Settings](#-cachyos-settings)
  - 🧠 [scx-scheds and scx-tools](#-scx-scheds-and-scx-tools)
  - 🪄 [scx-manager](#-scx-manager)
  - 😇 [ananicy-cpp](#-ananicy-cpp)
- 🤝 [Contributing](#-contributing)
- 📜 [License](#-license)

## 🚀 Quick start

In a hurry? We've got you! 🎉 On a regular Fedora Workstation install with an `x86-64-v3` CPU, these four commands are all you need:

```bash
sudo dnf copr enable bieszczaders/kernel-cachyos
sudo dnf install kernel-cachyos kernel-cachyos-devel-matched
sudo setsebool -P domain_kernel_load_modules on
sudo systemctl reboot
```

That's it, enjoy your speedy new kernel! ⚡ Read on for other kernel variants, Atomic Desktops, Secure Boot and lots of lovely addons. 👇

# 🐧 Kernels

Pick your flavour! 🍦

| Package | Description | Minimum CPU level | LLVM-ThinLTO build |
| --- | --- | --- | --- |
| ⚡ `kernel-cachyos` | 1000 Hz kernel with BORE scheduler | `x86-64-v3` | ✅ `kernel-cachyos-lto` |
| 🛡️ `kernel-cachyos-lts` | LTS kernel with BORE scheduler | `x86-64-v2` (`x86-64-v3` on EPEL 10) | ✅ `kernel-cachyos-lts-lto` |
| ⏱️ `kernel-cachyos-rt` | Real-time kernel with BORE scheduler | `x86-64-v3` | ❌ |
| 🗄️ `kernel-cachyos-server` | 300 Hz kernel with default EEVDF scheduler | `x86-64-v2` | ❌ |

**🤔 Which one should I use?**

- 🖥️ Fedora Workstation and Silverblue: `kernel-cachyos` is your new best friend!
- 🗄️ Fedora Server, Cloud and CoreOS: `kernel-cachyos-server` has your back.
- 🔬 The LTS and real-time kernels are for special use cases (think embedded systems). Only use them if your application requires them.

🏠 GCC-built kernels live in [`bieszczaders/kernel-cachyos`](https://copr.fedorainfracloud.org/coprs/bieszczaders/kernel-cachyos/) and LLVM-ThinLTO builds in [`bieszczaders/kernel-cachyos-lto`](https://copr.fedorainfracloud.org/coprs/bieszczaders/kernel-cachyos-lto/). The COPR pages list the currently supported Fedora and EPEL releases.

## ✨ Features

So much goodness packed into one kernel! 🎁

**🌍 All kernels**

- 🛠️ Choice between `GCC` and `LLVM-ThinLTO` builds (see table above)
- 🍝 Cachy Sauce: tweaks for the scheduler and other settings
- 🗜️ Latest and improved ZSTD patchset
- 💾 Improved BFQ scheduler
- 🌐 BBRv3 `tcp_congestion_control`
- 📹 v4l2loopback modules included by default
- 🍒 Cherry-picked patches from Clear Linux
- ⏩ Backported patches from `linux-next`
- 🌈 OpenRGB and ACS Override support

**🎯 Variant-specific**

- 🏃 BORE scheduler on all kernels except `kernel-cachyos-server`
- 🧠 sched-ext support (`kernel-cachyos` only)
- 🔥 AMD P-State Preferred Core, AMD CPB Switch and upstream `amd-pstate` enhancements (`kernel-cachyos` only)
- 🍷 NTSync patched and integrated into the kernel (`kernel-cachyos` only)
- FUA Disabled for Kingston KC 3000 and Fury Renegade drives (**ONLY ON REGULAR KERNEL, NOT ON LTS NOR SERVER KERNEL (may come in the future)**)


## 📦 Installation

Ready? Let's get you set up! 🥳

### 🔍 Check CPU support

First, let's see what your CPU can do. 💪 List the `x86-64` levels it supports and compare them with the table above:

```bash
/lib64/ld-linux-x86-64.so.2 --help | grep "(supported, searched)"
```

### 🎩 Fedora (dnf)

1. 🔓 Enable **one** of the COPR repositories:

   ```bash
   sudo dnf copr enable bieszczaders/kernel-cachyos      # GCC-built kernels
   # or
   sudo dnf copr enable bieszczaders/kernel-cachyos-lto  # LLVM-ThinLTO-built kernels
   ```

2. 📥 Install a kernel together with its matching `devel` package:

   ```bash
   # Default kernel
   sudo dnf install kernel-cachyos kernel-cachyos-devel-matched              # GCC
   sudo dnf install kernel-cachyos-lto kernel-cachyos-lto-devel-matched      # LLVM-ThinLTO

   # LTS kernel
   sudo dnf install kernel-cachyos-lts kernel-cachyos-lts-devel-matched          # GCC
   sudo dnf install kernel-cachyos-lts-lto kernel-cachyos-lts-lto-devel-matched  # LLVM-ThinLTO

   # Real-time kernel
   sudo dnf install kernel-cachyos-rt kernel-cachyos-rt-devel-matched

   # Server kernel
   sudo dnf install kernel-cachyos-server kernel-cachyos-server-devel-matched
   ```

3. 🛡️ Allow kernel modules to load under SELinux (enabled by default on Fedora):

   ```bash
   sudo setsebool -P domain_kernel_load_modules on
   ```

4. 🔄 Reboot and confirm the running kernel:

   ```bash
   uname -r
   ```

   See `cachyos` in the output? Woohoo, you made it! 🎉🎊

> [!WARNING]
> 🔐 These kernels are not signed for Secure Boot. If Secure Boot is enabled, disable it in your firmware settings or turn off signature validation with `sudo mokutil --disable-validation`. You will be asked to set a password and to confirm the change in the MOK manager on the next boot.

### 💠 Fedora Atomic Desktops

Silverblue, Kinoite and all the other `rpm-ostree` based friends are welcome too! 🤗

1. 🔐 If Secure Boot is enabled, allow unsigned kernels (see the warning above):

   ```bash
   sudo mokutil --disable-validation
   ```

2. 🔓 Add the COPR repository:

   ```bash
   REPO=kernel-cachyos   # or kernel-cachyos-lto for LLVM-ThinLTO builds
   FEDORA=$(rpm -E %fedora)

   sudo curl -fLo "/etc/pki/rpm-gpg/COPR-RPM-SIG-bieszczaders-$REPO" \
     "https://download.copr.fedorainfracloud.org/results/bieszczaders/$REPO/pubkey.gpg"
   sudo curl -fLo "/etc/yum.repos.d/bieszczaders-$REPO-fedora-$FEDORA.repo" \
     "https://copr.fedorainfracloud.org/coprs/bieszczaders/$REPO/repo/fedora-$FEDORA/bieszczaders-$REPO-fedora-$FEDORA.repo"
   sudo sed -i "s|^gpgkey=.*|gpgkey=file:///etc/pki/rpm-gpg/COPR-RPM-SIG-bieszczaders-$REPO|" \
     "/etc/yum.repos.d/bieszczaders-$REPO-fedora-$FEDORA.repo"
   ```

3. 🔁 Replace the stock kernel:

   ```bash
   # GCC
   sudo rpm-ostree override remove kernel kernel-core kernel-modules kernel-modules-core kernel-modules-extra --install kernel-cachyos
   # or LLVM-ThinLTO
   sudo rpm-ostree override remove kernel kernel-core kernel-modules kernel-modules-core kernel-modules-extra --install kernel-cachyos-lto
   ```

4. 🔄 Reboot and enjoy! 🎉

   ```bash
   sudo systemctl reboot
   ```

#### 🦖 Bluefin

Bluefin fans, we didn't forget you! 💙 A few more packages have to be removed in step 3:

```bash
# GCC
sudo rpm-ostree override remove kernel kernel-core kernel-modules kernel-modules-core kernel-modules-extra kernel-devel-matched kmod-v4l2loopback v4l2loopback --install kernel-cachyos
# or LLVM-ThinLTO
sudo rpm-ostree override remove kernel kernel-core kernel-modules kernel-modules-core kernel-modules-extra kernel-devel-matched kmod-v4l2loopback v4l2loopback --install kernel-cachyos-lto
```

### 🥇 Make CachyOS the default kernel

Fedora boots the kernel that `dnf` updated most recently. With several kernels installed, the default can therefore flip between CachyOS and the stock kernel. 🙃 Good news: the DNF5 actions plugin can reset the default to the latest CachyOS kernel after every kernel update! 🪄

```bash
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

🛟 The stock Fedora kernel stays installed, so you can pick it from the boot menu if a CachyOS update goes wrong.

### 🧹 Uninstalling

Leaving so soon? 🥺 No hard feelings! Boot into the stock Fedora kernel first, then:

```bash
sudo dnf remove 'kernel-cachyos*'
sudo dnf copr remove bieszczaders/kernel-cachyos   # or kernel-cachyos-lto
sudo rm -f /etc/dnf/libdnf5-plugins/actions.d/cachy-default.actions
```

On Atomic Desktops:

```bash
sudo rpm-ostree override reset kernel kernel-core kernel-modules kernel-modules-core kernel-modules-extra --uninstall kernel-cachyos
sudo systemctl reboot
```

You're always welcome back! 👋💙

# 🧩 Addons

The cherry on top! 🍒 Extra packages that complement the kernels, hosted in [`bieszczaders/kernel-cachyos-addons`](https://copr.fedorainfracloud.org/coprs/bieszczaders/kernel-cachyos-addons/).

| Package | Description |
| --- | --- |
| 🔧 [`cachyos-settings`](https://github.com/CachyOS/CachyOS-Settings) | Settings used in CachyOS (modprobe config, udev rules, etc.) packaged for Fedora |
| 🧠 [`scx-scheds`](https://github.com/sched-ext/scx), `scx-tools` | sched-ext schedulers and the tools to manage them. Also available as `-git` packages |
| 🪄 [`scx-manager`](https://github.com/CachyOS/scx-manager/) | Simple GUI for managing sched-ext schedulers via `scx_loader` |
| 😇 [`ananicy-cpp`](https://gitlab.com/ananicy-cpp/ananicy-cpp/) with [`cachyos-ananicy-rules`](https://github.com/CachyOS/ananicy-rules) | Auto nice daemon with rules support |

🔓 Enable the repository first:

```bash
sudo dnf copr enable bieszczaders/kernel-cachyos-addons
```

💠 On Atomic Desktops, follow step 2 of [Fedora Atomic Desktops](#-fedora-atomic-desktops) with `REPO=kernel-cachyos-addons`.

## 🔧 CachyOS-Settings

Bring the CachyOS tuning magic to your Fedora box! ✨

```bash
sudo dnf do --action=remove zram-generator-defaults systemd-oomd-defaults \
            --action=install cachyos-settings
sudo dracut -f
```

## 🧠 scx-scheds and scx-tools

Swap CPU schedulers on the fly. How cool is that? 😎

> [!NOTE]
> 📦 Since version 1.0.18, `scx_loader` and `scxctl` live in a separate repository. Install `scx-tools` if you want to keep using them.

| | 🏷️ Release packages | 🌱 Git packages |
| --- | --- | --- |
| 🎩 Fedora (dnf) | `sudo dnf install scx-scheds scx-tools` | `sudo dnf install scx-scheds-git scx-tools-git` |
| 💠 Atomic Desktops | `sudo rpm-ostree install scx-scheds scx-tools` | `sudo rpm-ostree install scx-scheds-git scx-tools-git` |

On Atomic Desktops, reboot afterwards with `sudo systemctl reboot`. 🔄

🎛️ Use [`scxctl`](https://github.com/sched-ext/scx-loader/blob/main/crates/scxctl/README.md) to start or switch schedulers with profiles or custom flags. 📖 A friendly usage guide is waiting for you in the [CachyOS wiki](https://wiki.cachyos.org/configuration/sched-ext/).

## 🪄 scx-manager

Prefer clicking over typing? 🖱️ There's a GUI for that!

```bash
sudo dnf install scx-manager
```

## 😇 ananicy-cpp

Keep your processes playing nicely together! 🤗

```bash
sudo dnf install ananicy-cpp
sudo systemctl enable --now ananicy-cpp
```

> [!NOTE]
> 💡 ananicy-cpp is usually fine to run alongside sched-ext schedulers. If you experience stalls or instability, disable it as a troubleshooting step. See the [CachyOS wiki](https://wiki.cachyos.org/configuration/sched-ext/#ananicy-cpp--sched-ext).

# 🤝 Contributing

Found a bug? 🐛 Got an idea? 💡 We'd love to hear from you! Bug reports and pull requests are always welcome. 🎉 Please read [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md) first, and report problems in the [issue tracker](https://github.com/CachyOS/copr-linux-cachyos/issues).

# 📜 License

Licensed under [GPL-3.0](LICENSE.md). Free software, forever! 💚

<div align="center">
  <p>🌟 Enjoying the kernels? Give the repo a star and share the joy! 🌟</p>
  <p>Happy computing! 🐧💙🚀</p>
</div>
