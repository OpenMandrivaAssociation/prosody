%define debug_package %{nil}

Name:       prosody
Version:    13.0.8
Release:    4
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
BuildRequires:	make
BuildRequires: lua
BuildRequires: lua-devel pkgconfig(openssl) pkgconfig(icu-uc) idn-devel
Source100: prosody.rpmlintrc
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
# configure only accepts Lua 5.2 through 5.4 in _VERSION.
sed -i 's/5%\.\[234\]/5%.[2-5]/' configure
# Lua 5.5 spells the version as LUA_VERSION_MINOR_N, not as a 50x literal.
sed -i 's|^   header_version=.*LUA_VERSION_NUM.*|   header_version=$(sed -n '\''s/^#define LUA_VERSION_MINOR_N[[:space:]]*\\([0-9][0-9]*\\).*/5.\\1/p'\'' "$lua_h")|' configure

%conf
./configure \
	--ostype=%{_target_os} \
	--with-lua=%{_prefix} \
	--with-lua-bin=%{_bindir} \
	--lua-suffix=5.5 \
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
