%define _disable_source_fetch 0
%define debug_package %{nil}

Name:           cachyos-settings
Release:        2%{?dist}
Version:        1.4.9
Summary:        CachyOS-Settings ported to Fedora
License:        GPL-3.0-or-later
URL:            https://github.com/CachyOS/CachyOS-Settings
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz

Requires:       zram-generator
Requires:       lua-luv
%if 0%{?fedora}
Requires:       systemd-resolved
%endif
Provides:       systemd-oomd-defaults
Provides:       zram-generator-defaults
Provides:       kerver
Conflicts:      systemd-oomd-defaults
Conflicts:      zram-generator-defaults
Obsoletes:      bore-sysctl

%description
    CachyOS-Settings for Fedora based systems

%prep
    %autosetup -p1 -n CachyOS-Settings-%{version}

%install
    install -d %{buildroot}/%{_bindir}
    install -d %{buildroot}/%{_prefix}/lib
    cp %{_builddir}/CachyOS-Settings-%{version}/usr/{bin,lib} %{buildroot}/%{_prefix} -r
    mv %{buildroot}/%{_prefix}/lib/modprobe.d/nvidia.conf %{buildroot}/%{_prefix}/lib/modprobe.d/nvidia_cachyos.conf
    # Rename coredump as Bluefin already has a coredump.conf
    mv %{buildroot}/%{_prefix}/lib/tmpfiles.d/coredump.conf %{buildroot}/%{_prefix}/lib/tmpfiles.d/00-cachyos-coredump.conf
%if 0%{?rhel}
    rm -f %{buildroot}/%{_prefix}/lib/NetworkManager/conf.d/dns.conf
%endif
    # Rename conflicting sbctl-batch-sign to avoid conflict with Fedora sbctl package
    if [ -f %{buildroot}/%{_bindir}/sbctl-batch-sign ]; then
        mv %{buildroot}/%{_bindir}/sbctl-batch-sign %{buildroot}/%{_bindir}/sbctl-batch-sign-cachyos
    fi
    chmod +x %{buildroot}/%{_bindir}/*

%files
    %{_bindir}/sbctl-batch-sign-cachyos
    %{_bindir}/*
    %{_prefix}/lib/*

%changelog
%autochangelog






