%bcond_without python3
%bcond_without gtk_doc
%bcond_without btrfs
%bcond_without crypto
%bcond_without dm
%bcond_without loop
%bcond_without lvm
%bcond_without lvm_dbus
%bcond_without mdraid
%bcond_without mpath
%bcond_without swap
%bcond_without part
%bcond_without fs
%bcond_with nvdimm
%bcond_without gi
%bcond_with escrow
%bcond_without tools
%bcond_without nvme
%bcond_without smart
%bcond_without smartmontools

Name:           libblockdev
Version:        3.3.0
Release:        1%{?dist}
Summary:        Library for managing storage devices
Summary(ru):    Библиотека для управления устройствами хранения данных
License:        LGPL-2.1-or-later
URL:            https://github.com/storaged-project/libblockdev
Source0:        https://github.com/storaged-project/libblockdev/releases/download/%{version}/%{name}-%{version}.tar.gz
Patch0:         https://src.fedoraproject.org/rpms/libblockdev/raw/rawhide/f/0001-Add-function-to-set-persistent-flags-for-LUKS.patch
# RU: Исправление для libatasmart (см. RHEL-80620).
# EN: Fix for libatasmart (see RHEL-80620).
Patch1:         https://src.fedoraproject.org/rpms/libblockdev/raw/rawhide/f/libatasmart-overall_drive_self-assessment.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  glib-devel
BuildRequires:  kmod-devel
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig

%if %{with gi}
BuildRequires:  gobject-introspection-devel
%endif

%if %{with python3}
BuildRequires:  python3-devel
%endif

%if %{with gtk_doc}
BuildRequires:  gtk-doc
%endif

%if %{with btrfs} || %{with mdraid} || %{with tools}
BuildRequires:  libbytesize-devel
%endif

%if %{with crypto}
BuildRequires:  cryptsetup-devel >= 2.3.0
BuildRequires:  keyutils-devel
%if %{with escrow}
BuildRequires:  nss-devel
BuildRequires:  volume_key-devel >= 0.3.9-7
%endif
%endif

%if %{with dm} || %{with lvm} || %{with lvm_dbus} || %{with mpath}
BuildRequires:  device-mapper-devel
%endif

%if %{with dm}
BuildRequires:  systemd-devel
%endif

%if %{with lvm} || %{with lvm_dbus}
BuildRequires:  libyaml-devel
%endif

%if %{with fs}
BuildRequires:  e2fsprogs-devel
BuildRequires:  libuuid-devel
%endif

%if %{with nvdimm}
BuildRequires:  libuuid-devel
BuildRequires:  ndctl-devel
%endif

%if %{with nvme}
BuildRequires:  libnvme-devel
BuildRequires:  libuuid-devel
%endif

%if %{with part}
BuildRequires:  util-linux-devel
%endif

%if %{with smart}
BuildRequires:  libatasmart-devel >= 0.17
%endif

%if %{with smartmontools}
BuildRequires:  json-glib-devel
%endif

%if %{with tools}
BuildRequires:  parted-devel
%endif

# RU: Устаревшие подпакеты оставлены для корректного обновления.
# EN: Legacy subpackages are kept for correct upgrades.
Provides:       libblockdev-kbd = %{version}-%{release}
Obsoletes:      libblockdev-kbd < %{version}-%{release}
Provides:       libblockdev-vdo = %{version}-%{release}
Obsoletes:      libblockdev-vdo < %{version}-%{release}

%description
libblockdev is a library providing a convenient API for managing and configuring block devices.
It uses a plugin-based architecture to support various storage technologies such as LVM, MD RAID,
file systems and more. The library is intended for disk management tools and system utilities.

%description -l ru
libblockdev предоставляет удобный API для управления и настройки блочных устройств в системе.
Библиотека использует архитектуру плагинов для поддержки различных технологий хранения данных,
таких как LVM, MD RAID, файловые системы и другие. Предназначена для использования в утилитах
управления дисками и системных инструментах.

%package devel
Summary:        Development files for the libblockdev library
Summary(ru):    Файлы для разработки для библиотеки libblockdev
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

# RU: Устаревшие devel-подпакеты оставлены для корректного обновления.
# EN: Legacy devel subpackages are kept for correct upgrades.
Provides:       libblockdev-kbd-devel = %{version}-%{release}
Obsoletes:      libblockdev-kbd-devel < %{version}-%{release}
Provides:       libblockdev-vdo-devel = %{version}-%{release}
Obsoletes:      libblockdev-vdo-devel < %{version}-%{release}

%description -n %{name}-devel
This package contains header files and development libraries for building applications that use
libblockdev.

%description -l ru -n %{name}-devel
Подпакет devel содержит заголовочные файлы и библиотеки, необходимые для сборки приложений,
использующих libblockdev.

%if %{with python3}
%package -n python3-blockdev
Summary:        Python 3 bindings for libblockdev
Summary(ru):    Привязки Python 3 для libblockdev
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       python3-bytesize
Requires:       python3-gobject-base
%{?python_provide:%python_provide python3-blockdev}

%description -n python3-blockdev
Python 3 bindings for libblockdev used to manage storage technologies through the library API.

%description -l ru -n python3-blockdev
Подпакет python3-blockdev предоставляет интерфейс Python 3 для библиотеки libblockdev,
используемой для управления различными технологиями хранения данных через API библиотеки.
%endif

%package utils
Summary:        Utility library for libblockdev
Summary(ru):    Вспомогательная библиотека для libblockdev

%description -n %{name}-utils
Utility shared library used by libblockdev plugins and tools.

%description -l ru -n %{name}-utils
Вспомогательная разделяемая библиотека, используемая плагинами и инструментами libblockdev.

%package utils-devel
Summary:        Development files for the libblockdev utility library
Summary(ru):    Файлы для разработки утилитарной библиотеки libblockdev
Requires:       %{name}-utils%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-utils-devel
Headers and pkg-config file for developing software that uses the libblockdev utility library.

%description -l ru -n %{name}-utils-devel
Заголовочные файлы и pkg-config для разработки ПО, использующего утилитарную библиотеку libblockdev.

%if %{with btrfs}
%package btrfs
Summary:        Btrfs plugin for libblockdev
Summary(ru):    Плагин Btrfs для libblockdev
Requires:       btrfs-progs

%description -n %{name}-btrfs
Btrfs plugin for libblockdev.

%description -l ru -n %{name}-btrfs
Плагин Btrfs для libblockdev.

%package btrfs-devel
Summary:        Development files for the libblockdev Btrfs plugin
Summary(ru):    Файлы для разработки плагина Btrfs для libblockdev
Requires:       %{name}-btrfs%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-btrfs-devel
Headers for developing software using the libblockdev Btrfs plugin.

%description -l ru -n %{name}-btrfs-devel
Заголовочные файлы для разработки ПО, использующего плагин Btrfs библиотеки libblockdev.
%endif

%if %{with crypto}
%package crypto
Summary:        Crypto plugin for libblockdev
Summary(ru):    Криптографический плагин для libblockdev

%description -n %{name}-crypto
Crypto plugin providing disk encryption support for libblockdev.

%description -l ru -n %{name}-crypto
Криптографический плагин, обеспечивающий поддержку шифрования дисков в libblockdev.

%package crypto-devel
Summary:        Development files for the libblockdev crypto plugin
Summary(ru):    Файлы для разработки crypto-плагина для libblockdev
Requires:       %{name}-crypto%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-crypto-devel
Headers for developing software using the libblockdev crypto plugin.

%description -l ru -n %{name}-crypto-devel
Заголовочные файлы для разработки ПО, использующего crypto-плагин библиотеки libblockdev.
%endif

%if %{with dm}
%package dm
Summary:        Device-mapper plugin for libblockdev
Summary(ru):    Плагин device-mapper для libblockdev
Requires:       device-mapper

%description -n %{name}-dm
Device-mapper plugin for libblockdev.

%description -l ru -n %{name}-dm
Плагин device-mapper для libblockdev.

%package dm-devel
Summary:        Development files for the libblockdev device-mapper plugin
Summary(ru):    Файлы для разработки dm-плагина для libblockdev
Requires:       %{name}-dm%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       device-mapper-devel
Requires:       glib-devel
Requires:       systemd-devel

%description -n %{name}-dm-devel
Headers for developing software using the libblockdev device-mapper plugin.

%description -l ru -n %{name}-dm-devel
Заголовочные файлы для разработки ПО, использующего dm-плагин библиотеки libblockdev.
%endif

%if %{with fs}
%package fs
Summary:        File system plugin for libblockdev
Summary(ru):    Плагин файловых систем для libblockdev

%description -n %{name}-fs
File system plugin for libblockdev.

%description -l ru -n %{name}-fs
Плагин файловых систем для libblockdev.

%package fs-devel
Summary:        Development files for the libblockdev file system plugin
Summary(ru):    Файлы для разработки fs-плагина для libblockdev
Requires:       %{name}-fs%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-fs-devel
Headers for developing software using the libblockdev file system plugin.

%description -l ru -n %{name}-fs-devel
Заголовочные файлы для разработки ПО, использующего fs-плагин библиотеки libblockdev.
%endif

%if %{with loop}
%package loop
Summary:        Loop device plugin for libblockdev
Summary(ru):    Плагин loop-устройств для libblockdev

%description -n %{name}-loop
Loop device plugin for libblockdev.

%description -l ru -n %{name}-loop
Плагин loop-устройств для libblockdev.

%package loop-devel
Summary:        Development files for the libblockdev loop plugin
Summary(ru):    Файлы для разработки loop-плагина для libblockdev
Requires:       %{name}-loop%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-loop-devel
Headers for developing software using the libblockdev loop plugin.

%description -l ru -n %{name}-loop-devel
Заголовочные файлы для разработки ПО, использующего loop-плагин библиотеки libblockdev.
%endif

%if %{with lvm}
%package lvm
Summary:        LVM plugin for libblockdev
Summary(ru):    Плагин LVM для libblockdev
Requires:       lvm2

%description -n %{name}-lvm
LVM plugin for libblockdev.

%description -l ru -n %{name}-lvm
Плагин LVM для libblockdev.

%package lvm-devel
Summary:        Development files for the libblockdev LVM plugin
Summary(ru):    Файлы для разработки LVM-плагина для libblockdev
Requires:       %{name}-lvm%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-lvm-devel
Headers for developing software using the libblockdev LVM plugin.

%description -l ru -n %{name}-lvm-devel
Заголовочные файлы для разработки ПО, использующего LVM-плагин библиотеки libblockdev.
%endif

%if %{with lvm_dbus}
%package lvm-dbus
Summary:        LVM D-Bus plugin for libblockdev
Summary(ru):    Плагин LVM D-Bus для libblockdev

%description -n %{name}-lvm-dbus
LVM D-Bus plugin for libblockdev.

%description -l ru -n %{name}-lvm-dbus
Плагин LVM D-Bus для libblockdev.

%package lvm-dbus-devel
Summary:        Development files for the libblockdev LVM D-Bus plugin
Summary(ru):    Файлы для разработки плагина LVM D-Bus для libblockdev
Requires:       %{name}-lvm-dbus%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-lvm-dbus-devel
Headers for developing software using the libblockdev LVM D-Bus plugin.

%description -l ru -n %{name}-lvm-dbus-devel
Заголовочные файлы для разработки ПО, использующего LVM D-Bus плагин библиотеки libblockdev.
%endif

%if %{with mdraid}
%package mdraid
Summary:        MD RAID plugin for libblockdev
Summary(ru):    Плагин MD RAID для libblockdev
Requires:       mdadm

%description -n %{name}-mdraid
MD RAID plugin for libblockdev.

%description -l ru -n %{name}-mdraid
Плагин MD RAID для libblockdev.

%package mdraid-devel
Summary:        Development files for the libblockdev MD RAID plugin
Summary(ru):    Файлы для разработки MD RAID плагина для libblockdev
Requires:       %{name}-mdraid%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-mdraid-devel
Headers for developing software using the libblockdev MD RAID plugin.

%description -l ru -n %{name}-mdraid-devel
Заголовочные файлы для разработки ПО, использующего MD RAID плагин библиотеки libblockdev.
%endif

%if %{with mpath}
%package mpath
Summary:        Multipath plugin for libblockdev
Summary(ru):    Плагин multipath для libblockdev

%description -n %{name}-mpath
Multipath plugin for libblockdev.

%description -l ru -n %{name}-mpath
Плагин multipath для libblockdev.

%package mpath-devel
Summary:        Development files for the libblockdev multipath plugin
Summary(ru):    Файлы для разработки multipath-плагина для libblockdev
Requires:       %{name}-mpath%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-mpath-devel
Headers for developing software using the libblockdev multipath plugin.

%description -l ru -n %{name}-mpath-devel
Заголовочные файлы для разработки ПО, использующего multipath-плагин библиотеки libblockdev.
%endif

%if %{with nvdimm}
%package nvdimm
Summary:        NVDIMM plugin for libblockdev
Summary(ru):    Плагин NVDIMM для libblockdev
Requires:       ndctl

%description -n %{name}-nvdimm
NVDIMM plugin for libblockdev.

%description -l ru -n %{name}-nvdimm
Плагин NVDIMM для libblockdev.

%package nvdimm-devel
Summary:        Development files for the libblockdev NVDIMM plugin
Summary(ru):    Файлы для разработки NVDIMM-плагина для libblockdev
Requires:       %{name}-nvdimm%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-nvdimm-devel
Headers for developing software using the libblockdev NVDIMM plugin.

%description -l ru -n %{name}-nvdimm-devel
Заголовочные файлы для разработки ПО, использующего NVDIMM-плагин библиотеки libblockdev.
%endif

%if %{with nvme}
%package nvme
Summary:        NVMe plugin for libblockdev
Summary(ru):    Плагин NVMe для libblockdev

%description -n %{name}-nvme
NVMe plugin for libblockdev.

%description -l ru -n %{name}-nvme
Плагин NVMe для libblockdev.

%package nvme-devel
Summary:        Development files for the libblockdev NVMe plugin
Summary(ru):    Файлы для разработки NVMe-плагина для libblockdev
Requires:       %{name}-nvme%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-nvme-devel
Headers for developing software using the libblockdev NVMe plugin.

%description -l ru -n %{name}-nvme-devel
Заголовочные файлы для разработки ПО, использующего NVMe-плагин библиотеки libblockdev.
%endif

%if %{with part}
%package part
Summary:        Partitioning plugin for libblockdev
Summary(ru):    Плагин разметки дисков для libblockdev
Requires:       util-linux

%description -n %{name}-part
Partitioning plugin for libblockdev.

%description -l ru -n %{name}-part
Плагин разметки дисков для libblockdev.

%package part-devel
Summary:        Development files for the libblockdev partitioning plugin
Summary(ru):    Файлы для разработки part-плагина для libblockdev
Requires:       %{name}-part%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-part-devel
Headers for developing software using the libblockdev partitioning plugin.

%description -l ru -n %{name}-part-devel
Заголовочные файлы для разработки ПО, использующего плагин разметки дисков libblockdev.
%endif

%if %{with smart}
%package smart
Summary:        SMART plugin for libblockdev
Summary(ru):    Плагин SMART для libblockdev

%description -n %{name}-smart
SMART plugin for libblockdev.

%description -l ru -n %{name}-smart
Плагин SMART для libblockdev.

%package smart-devel
Summary:        Development files for the libblockdev SMART plugin
Summary(ru):    Файлы для разработки SMART-плагина для libblockdev
Requires:       %{name}-smart%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-smart-devel
Headers for developing software using the libblockdev SMART plugin.

%description -l ru -n %{name}-smart-devel
Заголовочные файлы для разработки ПО, использующего SMART-плагин библиотеки libblockdev.
%endif

%if %{with smartmontools}
%package smartmontools
Summary:        smartmontools plugin for libblockdev
Summary(ru):    Плагин smartmontools для libblockdev
Requires:       smartmontools >= 7.0

%description -n %{name}-smartmontools
Plugin integrating smartmontools support with libblockdev.

%description -l ru -n %{name}-smartmontools
Плагин интеграции smartmontools с libblockdev.

%package smartmontools-devel
Summary:        Development files for the libblockdev smartmontools plugin
Summary(ru):    Файлы для разработки smartmontools-плагина для libblockdev
Requires:       %{name}-smartmontools%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-smartmontools-devel
Headers for developing software using the libblockdev smartmontools plugin.

%description -l ru -n %{name}-smartmontools-devel
Заголовочные файлы для разработки ПО, использующего smartmontools-плагин библиотеки libblockdev.
%endif

%if %{with swap}
%package swap
Summary:        Swap plugin for libblockdev
Summary(ru):    Плагин swap для libblockdev
Requires:       util-linux

%description -n %{name}-swap
Swap plugin for libblockdev.

%description -l ru -n %{name}-swap
Плагин swap для libblockdev.

%package swap-devel
Summary:        Development files for the libblockdev swap plugin
Summary(ru):    Файлы для разработки swap-плагина для libblockdev
Requires:       %{name}-swap%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-swap-devel
Headers for developing software using the libblockdev swap plugin.

%description -l ru -n %{name}-swap-devel
Заголовочные файлы для разработки ПО, использующего swap-плагин библиотеки libblockdev.
%endif

%if %{with tools}
%package tools
Summary:        Command-line tools for libblockdev
Summary(ru):    Инструменты командной строки для libblockdev
Requires:       %{name}%{?_isa} = %{version}-%{release}

%if %{with lvm}
Requires:       %{name}-lvm%{?_isa} = %{version}-%{release}
%endif

%description -n %{name}-tools
Command-line tools built on top of libblockdev.

%description -l ru -n %{name}-tools
Инструменты командной строки, построенные на основе libblockdev.
%endif

%ifarch s390 s390x
%package s390
Summary:        s390 plugin for libblockdev
Summary(ru):    Плагин s390 для libblockdev
Requires:       s390utils

%description -n %{name}-s390
s390 specific plugin for libblockdev.

%description -l ru -n %{name}-s390
Специфичный для архитектуры s390 плагин для libblockdev.

%package s390-devel
Summary:        Development files for the libblockdev s390 plugin
Summary(ru):    Файлы для разработки s390-плагина для libblockdev
Requires:       %{name}-s390%{?_isa} = %{version}-%{release}
Requires:       %{name}-utils-devel%{?_isa} = %{version}-%{release}
Requires:       glib-devel

%description -n %{name}-s390-devel
Headers for developing software using the libblockdev s390 plugin.

%description -l ru -n %{name}-s390-devel
Заголовочные файлы для разработки ПО, использующего s390-плагин библиотеки libblockdev.
%endif

%package plugins-all
Summary:        All plugins for libblockdev
Summary(ru):    Все плагины для libblockdev
Requires:       %{name}%{?_isa} = %{version}-%{release}

%if %{with btrfs}
Requires:       %{name}-btrfs%{?_isa} = %{version}-%{release}
%endif
%if %{with crypto}
Requires:       %{name}-crypto%{?_isa} = %{version}-%{release}
%endif
%if %{with dm}
Requires:       %{name}-dm%{?_isa} = %{version}-%{release}
%endif
%if %{with fs}
Requires:       %{name}-fs%{?_isa} = %{version}-%{release}
%endif
%if %{with loop}
Requires:       %{name}-loop%{?_isa} = %{version}-%{release}
%endif
%if %{with lvm}
Requires:       %{name}-lvm%{?_isa} = %{version}-%{release}
%endif
%if %{with lvm_dbus}
Requires:       %{name}-lvm-dbus%{?_isa} = %{version}-%{release}
%endif
%if %{with mdraid}
Requires:       %{name}-mdraid%{?_isa} = %{version}-%{release}
%endif
%if %{with mpath}
Requires:       %{name}-mpath%{?_isa} = %{version}-%{release}
%endif
%if %{with nvdimm}
Requires:       %{name}-nvdimm%{?_isa} = %{version}-%{release}
%endif
%if %{with nvme}
Requires:       %{name}-nvme%{?_isa} = %{version}-%{release}
%endif
%if %{with part}
Requires:       %{name}-part%{?_isa} = %{version}-%{release}
%endif
%if %{with smart}
Requires:       %{name}-smart%{?_isa} = %{version}-%{release}
%endif
%if %{with smartmontools}
Requires:       %{name}-smartmontools%{?_isa} = %{version}-%{release}
%endif
%if %{with swap}
Requires:       %{name}-swap%{?_isa} = %{version}-%{release}
%endif
%ifarch s390 s390x
Requires:       %{name}-s390%{?_isa} = %{version}-%{release}
%endif

%description -n %{name}-plugins-all
A meta-package that installs all available libblockdev plugins.

%description -l ru -n %{name}-plugins-all
Мета-пакет, который устанавливает все доступные плагины libblockdev.

%prep
%autosetup -n %{name}-%{version} -p1

%build
# RU: Обход проблемы сборки на aarch64 (см. багрепорт 2247319).
# EN: Workaround for build issues on aarch64 (see bugreport 2247319).
%ifarch aarch64
find . -name Makefile.am -print0 | xargs -0 sed -i -e 's/-Werror//g'
%global _fortify_level 0
%global optflags %(echo %optflags | sed -e 's/-O2/-O0/g') -Wp,-D_FORTIFY_SOURCE=0
%endif

autoreconf -ivf

%if %{without python3}
%global python3_copts --without-python
%endif
%if %{without gtk_doc}
%global gtkdoc_copts --without-gtk-doc
%endif
%if %{without btrfs}
%global btrfs_copts --without-btrfs
%endif
%if %{without crypto}
%global crypto_copts --without-crypto
%else
%if %{without escrow}
%global crypto_copts --without-escrow
%endif
%endif
%if %{without dm}
%global dm_copts --without-dm
%endif
%if %{without loop}
%global loop_copts --without-loop
%endif
%if %{without lvm}
%global lvm_copts --without-lvm
%endif
%if %{without lvm_dbus}
%global lvm_dbus_copts --without-lvm_dbus
%endif
%if %{without mdraid}
%global mdraid_copts --without-mdraid
%endif
%if %{without mpath}
%global mpath_copts --without-mpath
%endif
%if %{without swap}
%global swap_copts --without-swap
%endif
%if %{without part}
%global part_copts --without-part
%endif
%if %{without fs}
%global fs_copts --without-fs
%endif
%if %{without nvdimm}
%global nvdimm_copts --without-nvdimm
%endif
%if %{without tools}
%global tools_copts --without-tools
%endif
%if %{without gi}
%global gi_copts --disable-introspection
%endif
%if %{without nvme}
%global nvme_copts --without-nvme
%endif
%if %{without smart}
%global smart_copts --without-smart
%endif
%if %{without smartmontools}
%global smartmontools_copts --without-smartmontools
%endif

%global configure_opts %{?python3_copts} %{?btrfs_copts} %{?crypto_copts} %{?dm_copts} %{?loop_copts} %{?lvm_copts} %{?lvm_dbus_copts} %{?mdraid_copts} %{?mpath_copts} %{?swap_copts} %{?part_copts} %{?fs_copts} %{?nvdimm_copts} %{?tools_copts} %{?gi_copts} %{?nvme_copts} %{?smart_copts} %{?smartmontools_copts}

%configure %{configure_opts}
%make_build

%install
%make_install

find %{buildroot} -type f -name '*.la' -delete
find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%{_fixperms} %{buildroot}

%ldconfig_scriptlets
%ldconfig_scriptlets utils

%if %{with btrfs}
%ldconfig_scriptlets btrfs
%endif
%if %{with crypto}
%ldconfig_scriptlets crypto
%endif
%if %{with dm}
%ldconfig_scriptlets dm
%endif
%if %{with fs}
%ldconfig_scriptlets fs
%endif
%if %{with loop}
%ldconfig_scriptlets loop
%endif
%if %{with lvm}
%ldconfig_scriptlets lvm
%endif
%if %{with lvm_dbus}
%ldconfig_scriptlets lvm-dbus
%endif
%if %{with mdraid}
%ldconfig_scriptlets mdraid
%endif
%if %{with mpath}
%ldconfig_scriptlets mpath
%endif
%if %{with nvdimm}
%ldconfig_scriptlets nvdimm
%endif
%if %{with nvme}
%ldconfig_scriptlets nvme
%endif
%if %{with part}
%ldconfig_scriptlets part
%endif
%if %{with smart}
%ldconfig_scriptlets smart
%endif
%if %{with smartmontools}
%ldconfig_scriptlets smartmontools
%endif
%if %{with swap}
%ldconfig_scriptlets swap
%endif
%ifarch s390 s390x
%ldconfig_scriptlets s390
%endif

%files
%license LICENSE
%{_libdir}/libblockdev.so.*
%if %{with gi}
%{_libdir}/girepository*/BlockDev*.typelib
%endif
%dir %{_sysconfdir}/libblockdev
%dir %{_sysconfdir}/libblockdev/3/conf.d
%config(noreplace) %{_sysconfdir}/libblockdev/3/conf.d/00-default.cfg

%files devel
%{_includedir}/blockdev/blockdev.h
%{_includedir}/blockdev/plugins.h
%dir %{_includedir}/blockdev
%{_libdir}/libblockdev.so
%{_libdir}/pkgconfig/blockdev.pc
%if %{with gtk_doc}
%{_datadir}/gtk-doc/html/libblockdev
%endif
%if %{with gi}
%{_datadir}/gir*/BlockDev*.gir
%endif

%if %{with python3}
%files -n python3-blockdev
%{python3_sitearch}/gi/overrides/BlockDev*
%endif

%files utils
%{_libdir}/libbd_utils.so.*

%files utils-devel
%{_includedir}/blockdev/dbus.h
%{_includedir}/blockdev/dev_utils.h
%{_includedir}/blockdev/exec.h
%{_includedir}/blockdev/extra_arg.h
%{_includedir}/blockdev/logging.h
%{_includedir}/blockdev/module.h
%{_includedir}/blockdev/sizes.h
%{_includedir}/blockdev/utils.h
%dir %{_includedir}/blockdev
%{_libdir}/libbd_utils.so
%{_libdir}/pkgconfig/blockdev-utils.pc

%if %{with btrfs}
%files btrfs
%{_libdir}/libbd_btrfs.so.*

%files btrfs-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/btrfs.h
%{_libdir}/libbd_btrfs.so
%endif

%if %{with crypto}
%files crypto
%{_libdir}/libbd_crypto.so.*

%files crypto-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/crypto.h
%{_libdir}/libbd_crypto.so
%endif

%if %{with dm}
%files dm
%{_libdir}/libbd_dm.so.*

%files dm-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/dm.h
%{_libdir}/libbd_dm.so
%endif

%if %{with fs}
%files fs
%{_libdir}/libbd_fs.so.*

%files fs-devel
%dir %{_includedir}/blockdev
%dir %{_includedir}/blockdev/fs
%{_includedir}/blockdev/fs.h
%{_includedir}/blockdev/fs/*.h
%{_libdir}/libbd_fs.so
%endif

%if %{with loop}
%files loop
%{_libdir}/libbd_loop.so.*

%files loop-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/loop.h
%{_libdir}/libbd_loop.so
%endif

%if %{with lvm}
%files lvm
%{_libdir}/libbd_lvm.so.*

%files lvm-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/lvm.h
%{_libdir}/libbd_lvm.so
%endif

%if %{with lvm_dbus}
%files lvm-dbus
%{_libdir}/libbd_lvm-dbus.so.*
%config(noreplace) %{_sysconfdir}/libblockdev/3/conf.d/10-lvm-dbus.cfg

%files lvm-dbus-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/lvm.h
%{_libdir}/libbd_lvm-dbus.so
%endif

%if %{with mdraid}
%files mdraid
%{_libdir}/libbd_mdraid.so.*

%files mdraid-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/mdraid.h
%{_libdir}/libbd_mdraid.so
%endif

%if %{with mpath}
%files mpath
%{_libdir}/libbd_mpath.so.*

%files mpath-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/mpath.h
%{_libdir}/libbd_mpath.so
%endif

%if %{with nvdimm}
%files nvdimm
%{_libdir}/libbd_nvdimm.so.*

%files nvdimm-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/nvdimm.h
%{_libdir}/libbd_nvdimm.so
%endif

%if %{with nvme}
%files nvme
%{_libdir}/libbd_nvme.so.*

%files nvme-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/nvme.h
%{_libdir}/libbd_nvme.so
%endif

%if %{with part}
%files part
%{_libdir}/libbd_part.so.*

%files part-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/part.h
%{_libdir}/libbd_part.so
%endif

%if %{with smart}
%files smart
%{_libdir}/libbd_smart.so.*

%files smart-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/smart.h
%{_libdir}/libbd_smart.so
%endif

%if %{with smartmontools}
%files smartmontools
%{_libdir}/libbd_smartmontools.so.*

%files smartmontools-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/smart.h
%{_libdir}/libbd_smartmontools.so
%endif

%if %{with swap}
%files swap
%{_libdir}/libbd_swap.so.*

%files swap-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/swap.h
%{_libdir}/libbd_swap.so
%endif

%if %{with tools}
%files tools
%{_bindir}/lvm-cache-stats
%{_bindir}/vfat-resize
%endif

%ifarch s390 s390x
%files s390
%{_libdir}/libbd_s390.so.*

%files s390-devel
%dir %{_includedir}/blockdev
%{_includedir}/blockdev/s390.h
%{_libdir}/libbd_s390.so
%endif

%files plugins-all
%{nil}

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 3.3.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
