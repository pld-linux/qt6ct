%define		qtver	6.2
Summary:	Qt6 Configuration Tool
Name:		qt6ct
Version:	0.11
Release:	1
License:	BSD
Group:		Applications
Source0:	https://www.opencode.net/api/v4/projects/5459/packages/generic/qt6ct/%{version}/%{name}-%{version}.tar.xz
# Source0-md5:	c4d19d7b7280a429a76be807bd5205eb
URL:		https://www.opencode.net/trialuser/qt6ct
BuildRequires:	Qt6Core-devel >= %{qtver}
BuildRequires:	Qt6Gui-devel >= %{qtver}
BuildRequires:	Qt6Widgets-devel >= %{qtver}
BuildRequires:	cmake >= 3.18.0
BuildRequires:	libstdc++-devel >= 6:8
BuildRequires:	qt6-build >= %{qtver}
BuildRequires:	qt6-linguist >= %{qtver}
BuildRequires:	qt6-qttools >= %{qtver}
BuildRequires:	rpmbuild(macros) >= 2.016
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
Requires:	Qt6Core >= %{qtver}
Requires:	Qt6Gui >= %{qtver}
Requires:	Qt6Widgets >= %{qtver}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
qt6ct allows users to configure Qt6 settings (theme, font, icons,
etc.) under DE/WM without Qt integration.

%prep
%setup -q

%build
%cmake -B build
%{__make} -C build

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -C build install \
	DESTDIR=$RPM_BUILD_ROOT

install -d $RPM_BUILD_ROOT%{_datadir}/%{name}/translations
cp -p src/qt6ct/translations/*.qm $RPM_BUILD_ROOT%{_datadir}/%{name}/translations

%find_lang %{name} --with-qm

%clean
rm -rf $RPM_BUILD_ROOT

%post
%update_desktop_database

%postun
%update_desktop_database_postun

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc AUTHORS COPYING ChangeLog README.md
%attr(755,root,root) %{_bindir}/qt6ct
%{_libdir}/libqt6ct-common.so.%{version}
%{_libdir}/qt6/plugins/platformthemes/libqt6ct.so
%{_libdir}/qt6/plugins/styles/libqt6ct-style.so
%dir %{_datadir}/qt6ct
%{_datadir}/qt6ct/colors
%{_datadir}/qt6ct/qss
%{_desktopdir}/qt6ct.desktop
%dir %{_datadir}/qt6ct/translations
