%bcond_with qt
%bcond_with dvb

%global with_dvb 1

Name:           v4l-utils
Version:        1.32.0
Release:        1%{?dist}
Summary:        Utilities for video4linux and DVB devices
Summary(ru):    Утилиты для video4linux и DVB устройств
License:        GPL-2.0-or-later AND GPL-2.0-only AND (GPL-2.0-only OR BSD-3-Clause) AND LicenseRef-Fedora-Public-Domain AND HPND-sell-variant
URL:            http://www.linuxtv.org/downloads/v4l-utils/
Source0:        %{url}/v4l-utils-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: Патч для корректного расположения файлов в /usr/sbin (TODO: отправить апстриму).
# EN: Patch to place files correctly under /usr/sbin (TODO: submit upstream).
Patch0:         https://src.fedoraproject.org/rpms/v4l-utils/raw/rawhide/f/sbin-location.diff

BuildRequires:  alsa-lib-devel
BuildRequires:  clang
BuildRequires:  elfutils-libelf-devel
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  json-c-devel
BuildRequires:  kernel-headers
BuildRequires:  libbpf-devel
BuildRequires:  libjpeg-devel
BuildRequires:  make
BuildRequires:  meson >= 0.56
BuildRequires:  perl
BuildRequires:  systemd-devel
%if %{with qt}
BuildRequires:  desktop-file-utils
BuildRequires:  qt6-qt5compat-devel
BuildRequires:  qt6-qtbase-devel
%endif

Requires:       libv4l%{?_isa} = %{version}-%{release}
Requires:       systemd-udev

Provides:       edid-decode = %{version}-%{release}
Obsoletes:      edid-decode < 1

%description
v4l-utils is a collection of various video4linux (V4L), RC core and DVB utilities.
The main v4l-utils package contains cx18-ctl, ivtv-ctl, v4l2-ctl and v4l2-sysfs-path.

%description -l ru
v4l-utils — набор утилит для video4linux (V4L), RC core и DVB.
Основной пакет v4l-utils содержит cx18-ctl, ivtv-ctl, v4l2-ctl и v4l2-sysfs-path.

%package -n libv4l
Summary:        Collection of video4linux support libraries
Summary(ru):    Библиотеки поддержки video4linux
License:        LGPL-2.1-or-later AND GPL-2.0-or-later AND IJG-short AND BSD-2-Clause
URL:            http://hansdegoede.livejournal.com/3636.html

%description -n libv4l
libv4l is a collection of libraries that adds a thin abstraction layer on top of video4linux2 devices.
It helps applications support a wide variety of devices without device-specific code. It includes
libv4lconvert, libv4l1 and libv4l2.

%description -l ru -n libv4l
libv4l — набор библиотек, добавляющих тонкий абстрактный слой поверх устройств video4linux2.
Он помогает приложениям поддерживать широкий спектр устройств без отдельного кода для каждого.
В состав входят libv4lconvert, libv4l1 и libv4l2.

%package -n libv4l-devel
Summary:        Development files for libv4l
Summary(ru):    Файлы разработки для libv4l
License:        LGPL-2.1-or-later AND GPL-2.0-or-later AND IJG-short AND BSD-2-Clause
URL:            http://hansdegoede.livejournal.com/3636.html
Requires:       libv4l%{?_isa} = %{version}-%{release}

%description -n libv4l-devel
Development files needed to build applications that use libv4l.

%description -l ru -n libv4l-devel
Файлы разработки, необходимые для сборки приложений, использующих libv4l.

%package devel-tools
Summary:        Utilities for v4l2 / DVB driver development and debugging
Summary(ru):    Утилиты для разработки и отладки драйверов v4l2/DVB
License:        GPL-2.0-or-later AND GPL-2.0-only
Requires:       libv4l%{?_isa} = %{version}-%{release}

%description -n %{name}-devel-tools
Utilities for v4l2 driver authors: v4l2-compliance and v4l2-dbg.

%description -l ru -n %{name}-devel-tools
Утилиты для разработчиков драйверов v4l2: v4l2-compliance и v4l2-dbg.

%if %{with qt}
%package -n qv4l2
Summary:        QT v4l2 test control and streaming test application
Summary(ru):    Тестовое QT-приложение для управления и стриминга v4l2
License:        GPL-2.0-or-later AND CC-BY-SA-3.0
Requires:       libv4l%{?_isa} = %{version}-%{release}

%description -n qv4l2
QT v4l2 test control and streaming test application.

%description -l ru -n qv4l2
Тестовое QT-приложение для управления v4l2 и проверки потоковой передачи.
%endif

%if %{with dvb}
%package -n libdvbv5
Summary:        Libraries to control, scan and zap on Digital TV channels
Summary(ru):    Библиотеки для управления, сканирования и переключения цифровых ТВ-каналов
License:        LGPL-2.1-or-later AND LGPL-2.1-or-later WITH Linux-syscall-note

%description -n libdvbv5
Libraries to control, scan and zap on Digital TV channels.

%description -l ru -n libdvbv5
Библиотеки для управления, сканирования и переключения цифровых ТВ-каналов.

%package -n libdvbv5-gconv
Summary:        Gconv files with charsets for Digital TV
Summary(ru):    Файлы gconv с наборами символов для цифрового ТВ
License:        LGPL-2.1-or-later

%description -n libdvbv5-gconv
Some digital TV standards define their own charsets. This package adds support for them.

%description -l ru -n libdvbv5-gconv
Некоторые стандарты цифрового ТВ определяют собственные кодировки. Пакет добавляет поддержку этих кодировок.

%package -n libdvbv5-devel
Summary:        Development files for libdvbv5
Summary(ru):    Файлы разработки для libdvbv5
License:        LGPL-2.1-or-later AND LGPL-2.1-or-later WITH Linux-syscall-note
Requires:       libdvbv5%{?_isa} = %{version}-%{release}

%description -n libdvbv5-devel
Development files needed to build applications that use libdvbv5.

%description -l ru -n libdvbv5-devel
Файлы разработки, необходимые для сборки приложений, использующих libdvbv5.

%package -n dvb-tools
Summary:        Utilities for DVB devices
Summary(ru):    Утилиты для DVB устройств
License:        GPL-2.0-or-later AND GPL-2.0-only
Requires:       libdvbv5%{?_isa} = %{version}-%{release}
Requires:       libv4l%{?_isa} = %{version}-%{release}
Requires:       v4l-utils%{?_isa} = %{version}-%{release}

%description -n dvb-tools
Utilities and tools for DVB receivers.

%description -l ru -n dvb-tools
Утилиты и инструменты для DVB-приёмников.

%package -n rc-tools
Summary:        Utilities for RC core
Summary(ru):    Утилиты для RC core
License:        GPL-2.0-or-later AND GPL-2.0-only
Requires:       v4l-utils%{?_isa} = %{version}-%{release}

%description -n rc-tools
Utilities for Infrared receivers and transmitters using RC core.

%description -l ru -n rc-tools
Утилиты для инфракрасных приёмников и передатчиков, использующих RC core.
%endif

%prep
%autosetup -p1

%build
%meson \
    -Dbpf=auto \
    -Ddoxygen-doc=disabled \
    -Ddoxygen-man=false \
    -Ddoxygen-html=false \
%if !%{with dvb}
    -Dlibdvbv5=disabled \
%endif
%if !%{with qt}
    -Dqv4l2=disabled \
    -Dqvidcap=disabled \
%endif
    

%meson_build

%install
%meson_install
find %{buildroot} -type f -name '*.la' -delete

# RU: Драйвер удалён из апстрима.
# EN: Driver has been removed upstream.
rm -f %{buildroot}%{_bindir}/decode_tm6000
rm -f %{buildroot}%{_libdir}/{v4l1compat.so,v4l2convert.so}

%if %{with dvb}
mkdir -p %{buildroot}%{_libdir}/gconv/gconv-modules.d
mv %{buildroot}%{_libdir}/gconv/gconv-modules \
    %{buildroot}%{_libdir}/gconv/gconv-modules.d/libdvbv5.conf
%endif

%if %{with qt}
desktop-file-validate %{buildroot}%{_datadir}/applications/qv4l2.desktop
desktop-file-validate %{buildroot}%{_datadir}/applications/qvidcap.desktop
%endif

%find_lang %{name}
%if %{with dvb}
%find_lang libdvbv5
%endif

%post -n libv4l -p /sbin/ldconfig
%postun -n libv4l -p /sbin/ldconfig
%if %{with dvb}
%post -n libdvbv5 -p /sbin/ldconfig
%postun -n libdvbv5 -p /sbin/ldconfig
%endif

%files -f %{name}.lang
%doc README.md
%{_bindir}/cec-ctl
%{_bindir}/cec-follower
%{_bindir}/edid-decode
%{_bindir}/media-ctl
%{_bindir}/rds-ctl
%{_bindir}/v4l2-ctl
%{_bindir}/v4l2-sysfs-path
%{_bindir}/v4l2-tracer
%{_mandir}/man1/cec-ctl*.1*
%{_mandir}/man1/cec-follower*.1*
%{_mandir}/man1/edid-decode*.1*
%{_mandir}/man1/v4l*.1*
%exclude %{_mandir}/man1/v4l2-compliance.1*

%files -n %{name}-devel-tools
%doc README.md
%{_bindir}/cec-compliance
%{_bindir}/v4l2-compliance
%{_mandir}/man1/cec-compliance.1*
%{_mandir}/man1/v4l2-compliance.1*
%{_sbindir}/v4l2-dbg

%files -n libv4l
%license COPYING.libv4l COPYING
%doc README.libv4l
%dir %{_libdir}/libv4l
%{_libdir}/libv4l/v4l*
%{_libdir}/libv4l/plugins
%{_libdir}/libv4l*.so.*

%files -n libv4l-devel
%doc README.lib-multi-threading ChangeLog TODO
%{_includedir}/libv4l*.h
%{_libdir}/libv4l*.so
%{_libdir}/libv4l/ov*
%{_libdir}/libv4l/libv4l2tracer.so
%{_libdir}/pkgconfig/libv4l*.pc

%if %{with qt}
%files -n qv4l2
%doc README.md
%{_bindir}/qv4l2
%{_bindir}/qvidcap
%{_datadir}/applications/qv4l2.desktop
%{_datadir}/applications/qvidcap.desktop
%{_datadir}/icons/hicolor/*/apps/qv4l2.*
%{_datadir}/icons/hicolor/*/apps/qvidcap.*
%{_mandir}/man1/qv4l2.1*
%{_mandir}/man1/qvidcap.1*
%endif

%if %{with dvb}
%files -n libdvbv5 -f libdvbv5.lang
%license COPYING.libdvbv5 COPYING
%doc lib/libdvbv5/README
%{_libdir}/libdvbv5*.so.*

%files -n libdvbv5-gconv
%{_libdir}/gconv/*.so
%{_libdir}/gconv/gconv-modules.d/libdvbv5.conf

%files -n libdvbv5-devel
%{_includedir}/libdvbv5/*.h
%{_libdir}/libdvbv5*.so
%{_libdir}/pkgconfig/libdvbv5*.pc

%files -n dvb-tools
%{_bindir}/cx18-ctl
%{_bindir}/dvb*
%{_bindir}/ivtv-ctl
%{_mandir}/man1/dvb*.1*

%files -n rc-tools
%dir %{_sysconfdir}/rc_keymaps
%config(noreplace) %{_sysconfdir}/rc_maps.cfg
%{_udevrulesdir}/70-infrared.rules
%{_udevrulesdir}/../rc_keymaps/*
%{_libdir}/systemd/system/systemd-udevd.service.d/50-rc_keymap.conf
%{_bindir}/ir-ctl
%{_bindir}/ir-keytable
%{_mandir}/man1/ir*.1*
%{_mandir}/man5/rc_keymap*.5*
%endif

%changelog
* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 1.32.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
