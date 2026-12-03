%global luaver %(lua -e 'print(_VERSION)' | cut -d ' ' -f 2)

Name:		prosody
Version:	13.0.8
Release:	1
Summary:	Lua XMPP server
License:	MIT
Group:		System/Servers
URL:		https://prosody.im/
Source0:	https://prosody.im/downloads/source/%{name}-%{version}.tar.gz
Source1:	prosody.service
Source2:	prosody-localhost-cert

BuildRequires:	make
BuildRequires:	lua-devel
BuildRequires:	lua
BuildRequires:	pkgconfig(libcrypto)
BuildRequires:	pkgconfig(icu-uc)
BuildRequires:	pkgconfig(icu-i18n)
BuildRequires:	lua-sec
BuildRequires:	lua-socket
BuildRequires:	lua-expat
BuildRequires:	lua-filesystem
Requires:	lua
Requires:	lua-sec
Requires:	lua-socket
Requires:	lua-expat
Requires:	lua-filesystem
Requires:	openssl
Recommends:	lua-unbound

%description
Prosody is an XMPP server written in Lua. This package is Prosody 13,
which speaks the current protocol and loads Lua %{luaver} modules.
A configuration written for Prosody 0.8 or 0.9 cannot be loaded.

%prep
%autosetup -n %{name}-%{version}

%build
./configure \
	--ostype=linux \
	--prefix=%{_prefix} \
	--libdir=%{_libdir}/prosody \
	--sysconfdir=%{_sysconfdir}/prosody \
	--datadir=%{_localstatedir}/lib/prosody \
	--lua-version=%{luaver} \
	--with-lua-include=%{_includedir} \
	--with-lua-lib=%{_libdir} \
	--idn-library=icu \
	--c-compiler=%{__cc} \
	--linker=%{__cc} \
	--add-cflags="%{optflags}" \
	--no-example-certs
%make_build

%install
%make_install
# Foreground service: stdout is the journal. The upstream file targets
# are relative names that would land in the data directory.
sed -i \
	-e 's|info = "prosody.log";|info = "*console";|' \
	-e 's|error = "prosody.err";|error = "*console";|' \
	%{buildroot}%{_sysconfdir}/prosody/prosody.cfg.lua
install -D -m 0644 %{SOURCE1} %{buildroot}%{_unitdir}/prosody.service
install -D -m 0755 %{SOURCE2} %{buildroot}%{_libexecdir}/prosody-localhost-cert
mkdir -p %{buildroot}%{_sysusersdir}
cat > %{buildroot}%{_sysusersdir}/prosody.conf << 'EOF'
u prosody - "Prosody XMPP server" /var/lib/prosody /sbin/nologin
EOF
# Upstream installs the cert makefile here. It is BSD make and it writes
# private keys. prosody-localhost-cert generates the localhost pair.
rm -f %{buildroot}%{_sysconfdir}/prosody/certs/*
mkdir -p %{buildroot}%{_sysconfdir}/prosody/certs

%post
if [ -x /usr/bin/systemd-sysusers ]; then
	systemd-sysusers %{_sysusersdir}/prosody.conf || :
fi

# Prosody 0.8 configuration cannot be parsed by Prosody 13. Keep the
# old file and put the packaged configuration in place.
%triggerun -- prosody < 13.0.0
cfg=%{_sysconfdir}/prosody/prosody.cfg.lua
if [ -f "$cfg.rpmnew" ]; then
	mv -f "$cfg" "$cfg.pre-13"
	mv -f "$cfg.rpmnew" "$cfg"
	echo "Moved the pre-13 Prosody configuration to $cfg.pre-13" >&2
fi

%files
%doc doc/* README
%dir %{_sysconfdir}/prosody
%config(noreplace) %{_sysconfdir}/prosody/prosody.cfg.lua
%dir %{_sysconfdir}/prosody/certs
%{_bindir}/prosody
%{_bindir}/prosodyctl
%{_libdir}/prosody
%{_libexecdir}/prosody-localhost-cert
%{_mandir}/man1/prosodyctl.1*
%{_unitdir}/prosody.service
%{_sysusersdir}/prosody.conf
%attr(750,prosody,prosody) %dir %{_localstatedir}/lib/prosody
