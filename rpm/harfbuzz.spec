Name:    harfbuzz
Version: 15.2.0
Release: 1
Summary: Text shaping library
License: MIT
URL:     https://github.com/sailfishos/harfbuzz
Source0: %{name}-%{version}.tar.bz2
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(graphite2)
BuildRequires:  ragel
BuildRequires:  meson

%description
HarfBuzz is an implementation of the OpenType Layout engine.

%package devel
Summary:  Development files for Harfbuzz
Requires: %{name} = %{version}-%{release}
Requires: %{name}-icu = %{version}-%{release}

%description devel
Development package for the Harfbuzz library.

%package icu
Summary:  Harfbuzz ICU support library
Requires: %{name} = %{version}-%{release}

%description icu
Harfbuzz ICU support library.

%prep
%autosetup -n %{name}-%{version}/upstream

%build
export CFLAGS="${CFLAGS/-fexceptions/}"
export CXXFLAGS="${CXXFLAGS/-fexceptions/}"
%meson \
  -Dchafa=disabled \
  -Ddocs=disabled \
  -Dgobject=disabled \
  -Dgpu_demo=disabled \
  -Dintrospection=disabled
%meson_build

%install
%meson_install

# Sometimes fuzzing tests can time out running under qemu on OBS
%ifarch %{ix86} x86_64
%check
%meson_test
%endif

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%post icu -p /sbin/ldconfig
%postun icu -p /sbin/ldconfig

%files
%license COPYING
%{_libdir}/libharfbuzz.so.*
%{_libdir}/libharfbuzz-cairo.so.*
%{_libdir}/libharfbuzz-gpu.so.*
%{_libdir}/libharfbuzz-raster.so.*
%{_libdir}/libharfbuzz-subset.so.*
%{_libdir}/libharfbuzz-vector.so.*

%files devel
%doc NEWS AUTHORS README.md
%{_bindir}/hb-info
%{_bindir}/hb-view
%{_bindir}/hb-raster
%{_bindir}/hb-shape
%{_bindir}/hb-subset
%{_bindir}/hb-vector
%{_includedir}/harfbuzz/
%{_libdir}/libharfbuzz.so
%{_libdir}/pkgconfig/harfbuzz.pc
%{_libdir}/libharfbuzz-cairo.so
%{_libdir}/pkgconfig/harfbuzz-cairo.pc
%{_libdir}/libharfbuzz-gpu.so
%{_libdir}/pkgconfig/harfbuzz-gpu.pc
%{_libdir}/libharfbuzz-icu.so
%{_libdir}/pkgconfig/harfbuzz-icu.pc
%{_libdir}/libharfbuzz-raster.so
%{_libdir}/pkgconfig/harfbuzz-raster.pc
%{_libdir}/libharfbuzz-subset.so
%{_libdir}/pkgconfig/harfbuzz-subset.pc
%{_libdir}/libharfbuzz-vector.so
%{_libdir}/pkgconfig/harfbuzz-vector.pc
%{_libdir}/cmake/harfbuzz/harfbuzz-config.cmake

%files icu
%{_libdir}/libharfbuzz-icu.so.*
