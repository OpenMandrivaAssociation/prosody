%define debug_package %{nil}

Name:       prosody
Version:    13.0.8
Release:    1
Summary:    Light Lua Jabber/XMPP server
URL:        https://prosody.im/
Group:      System/Servers
License:    MIT
Requires(post):	rpm-helper
Requires(preun):    rpm-helper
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
Source1:    %{name}.init
Source2:    %{name}.sysconfig
Source3:    %{name}.config
Source4:    %{name}.sysusers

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

mkdir -p %{buildroot}%{_initrddir}
cat %{SOURCE1} > %{buildroot}%{_initrddir}/%{name}

mkdir -p %{buildroot}%{_sysconfdir}/sysconfig/
cat %{SOURCE2} > %{buildroot}%{_sysconfdir}/sysconfig/%{name}

cat %{SOURCE3} > %{buildroot}%{_sysconfdir}/%{name}/%{name}.cfg.lua 

mkdir -p %{buildroot}/%{_localstatedir}/lib/%{name}
mkdir -p %{buildroot}/%{_var}/run/%{name}/
install -D -m 644 %{SOURCE4} %{buildroot}%{_sysusersdir}/%{name}.conf

%files
%{_sysusersdir}/%{name}.conf
%doc doc/*
%config(noreplace) %{_sysconfdir}/%{name}/
%config(noreplace) %{_sysconfdir}/sysconfig/%{name}
%attr(755,root,root) %config(noreplace) %{_initrddir}/%{name}
%attr(700,%name,%name) %{_localstatedir}/lib/%{name}
%{_bindir}/%{name}ctl
%{_bindir}/%name
%{_prefix}/lib/%{name}
%attr(-,%name,%name) %{_var}/run/%{name}/
%{_mandir}/man1/%{name}ctl.*
