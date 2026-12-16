%define debug_package %{nil}

Name:       prosody
Version:    13.0.8
Release:    2
Summary:    Light Lua Jabber/XMPP server
URL:        https://prosody.im/
Group:      System/Servers
License:    MIT
Requires:   lua-sec
Requires:   lua-socket
Requires:   lua-expat
Requires:   lua-filesystem
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires: lua-devel pkgconfig(openssl) pkgconfig(icu-uc) idn-devel
Source0:    http://prosody.im/downloads/source/%{name}-%{version}.tar.gz
Source1:    %{name}.service
Source2:    %{name}.config
Source3:    %{name}.sysusers
Source4:    %{name}.tmpfiles

%description
Prosody is an exciting new server for Jabber/XMPP written in Lua. It aims to 
be easy to use, and light on resources. For developers it aims to give a 
flexible system on which to rapidly develop added functionality, or 
prototype new protocols

%prep
%autosetup -p1

%conf
./configure \
	--ostype=%{_target_os} \
	--with-lua=%{_prefix} \
	--with-lua-include=%{_includedir} \
	--prefix=%{_prefix}
 
%build
%make_build

%install
%makeinstall_std

cat %{SOURCE2} > %{buildroot}%{_sysconfdir}/%{name}/%{name}.cfg.lua

mkdir -p %{buildroot}/%{_localstatedir}/lib/%{name}
install -D -m 0644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service
install -D -m 0644 %{SOURCE3} %{buildroot}%{_sysusersdir}/%{name}.conf
install -D -m 0644 %{SOURCE4} %{buildroot}%{_tmpfilesdir}/%{name}.conf

%files
%{_sysusersdir}/%{name}.conf
%{_tmpfilesdir}/%{name}.conf
%{_unitdir}/%{name}.service
%doc doc/*
%config(noreplace) %{_sysconfdir}/%{name}/
%attr(700,%name,%name) %{_localstatedir}/lib/%{name}
%{_bindir}/%{name}ctl
%{_bindir}/%name
%{_prefix}/lib/%{name}
%{_mandir}/man1/%{name}ctl.*
