Name:           hyprlock
Version:        0.9.7
Release:        4
Summary:        Hyprland's GPU-accelerated screen locking utility
License:        BSD-3-Clause
Group:          Utility/Hyprland
URL:            https://github.com/hyprwm/hyprlock
Source0:        https://github.com/hyprwm/hyprlock/archive/v%{version}/%{name}-%{version}.tar.gz
Patch0:		https://github.com/hyprwm/hyprlock/commit/69dc06ac0e04c75a95b1ffdf71992bfb03663c3f.patch
Patch1:		https://github.com/hyprwm/hyprlock/commit/73969a083e28f5c58428c7239f7b44c32e5fe996.patch
Patch2:		https://github.com/hyprwm/hyprlock/commit/d09ac07189cbf600c6039778757de0dded9e2350.patch
Patch3:		https://github.com/hyprwm/hyprlock/commit/c6d16dbb92da2ba64b52f219da5a612f35ffdd2f.patch
Patch4:		https://github.com/hyprwm/hyprlock/commit/5e57c4b451d36db0d5a830b08c55891ab7c9c5ae.patch
Patch5:		https://github.com/hyprwm/hyprlock/commit/c19f5bb692149fc1892e30f1b6b089e4d66f51c6.patch
Patch6:		https://github.com/hyprwm/hyprlock/commit/ad15ab8b3036c3540b99c7cceecfc16c841a6470.patch
Patch7:		https://patch-diff.githubusercontent.com/raw/hyprwm/hyprlock/pull/1111.patch

BuildRequires:  cmake
BuildRequires:  make
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(hyprlang)
BuildRequires:  pkgconfig(hyprutils)
BuildRequires:  pkgconfig(hyprgraphics)
BuildRequires:  pkgconfig(hyprwayland-scanner)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libmagic)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(opengl)
BuildRequires:  pkgconfig(sdbus-c++)
BuildRequires:  pkgconfig(pam)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(xkbcommon)

Requires: hyprgraphics
Requires: hyprwayland-scanner

%description
Hyprland's simple, yet multi-threaded and GPU-accelerated screen locking utility.
Features:

    - uses the secure ext-session-lock protocol
    - full support for fractional-scale
    - fully GPU accelerated
    - multi-threaded resource acquisition for no hitches


%prep
%autosetup -p1

%build
%cmake -DCMAKE_BUILD_TYPE:STRING=Release
%make_build

%install
%make_install -C build

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/pam.d/%{name}
%{_datadir}/hypr/hyprlock.conf
