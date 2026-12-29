#
# Conditional build:
%bcond_without	pgsql	# PostgreSQL support
%bcond_without	mysql	# MySQL support
%bcond_without	sqlite	# SQLite support
%bcond_with	whoson	# whoson support
%bcond_without	sasl	# SASL support
%bcond_without	ldap	# LDAP support
%bcond_without	spf	# spf support
%bcond_with	dynamic # dynamic modules
%bcond_without	hiredis # redis support
%bcond_without	dmarc	# DMARC support (Exim-native)
%bcond_without	lmdb	# LMDB support
%bcond_without	json	# JSON lookup support
%bcond_without	tests	# smoke test of the built binary

%if "%{pld_release}" == "ac"
# hiredis build segfaults on ac-alpha
%undefine	with_hiredis
%endif

Summary:	University of Cambridge Mail Transfer Agent
Summary(pl.UTF-8):	Agent Transferu Poczty Uniwersytetu w Cambridge
Summary(pt_BR.UTF-8):	Servidor de correio eletrônico exim
Name:		exim
Version:	4.100.4
Release:	2
Epoch:		2
License:	GPL v2+
Group:		Networking/Daemons/SMTP
Source0:	https://ftp.exim.org/pub/exim/exim4/%{name}-%{version}.tar.bz2
# Source0-md5:	85db9ddb11387c6f00393bd62e93b55e
Source1:	https://ftp.exim.org/pub/exim/exim4/%{name}-html-%{version}.tar.bz2
# Source1-md5:	e798608192d4cc52ae0ffbd22a69ecd0
Source2:	%{name}.init
Source3:	%{name}.cron.db
Source4:	%{name}4.conf
Source5:	analyse-log-errors
Source6:	%{name}on.desktop
# 20021016: http://www.logic.univie.ac.at/~ametzler/debian/exim4manpages/
Source7:	%{name}4-man-021016.tar.bz2
# Source7-md5:	b552704ebf853a401946038a2b7e8e98
Source9:	%{name}.aliases
Source10:	newaliases
Source11:	%{name}.logrotate
Source12:	%{name}.sysconfig
Source14:	https://ftp.exim.org/pub/exim/exim4/old/config.samples.tar.bz2
# Source14-md5:	4b93321938a800caa6127c48ad60a42b
Source15:	%{name}4-smtp.pamd
Source16:	%{name}on.png
Source17:	%{name}-smoke-test.sh
# sh branch.sh
#Patch100:	%{name}-git.patch
## Patch100-md5:	fe575d6725ea2f58a423f51d20c33f71
Patch0:		%{name}4-EDITME.patch
Patch1:		%{name}4-monitor-EDITME.patch
Patch2:		%{name}4-cflags.patch

Patch4:		%{name}4-Makefile-Default.patch
# dlopen patch from debian
Patch5:		90_localscan_dlopen.dpatch
Patch6:		%{name}-spam-timeout.patch
Patch7:		autoreply-return-path.patch
Patch8:		%{name}-extract-leading-digits.patch
# Patch8 widens the field number; this bounds it before the int conversion
Patch9:		%{name}-extract-field-bounds.patch
Patch10:	%{name}-eval-overflow-check.patch
Patch11:	%{name}-forall-json-unwrap.patch
Patch12:	%{name}-store-verify-format.patch
Patch13:	%{name}-dmarc-domain-compare.patch
Patch14:	%{name}-dmarc-tag-case.patch
Patch15:	%{name}-dkim-auid-domain.patch
Patch16:	%{name}-dmarc-txt-record.patch
Patch17:	%{name}-dmarc-empty-tag.patch
Patch18:	%{name}-dmarc-ruf-size.patch
Patch19:	%{name}-dmarc-test-mode.patch
Patch20:	%{name}-dkim-nul-line.patch
Patch21:	%{name}-dkim-send-wireformat.patch
Patch22:	%{name}-readsocket-stale-fd.patch
Patch23:	%{name}-imapfolder-overflow.patch
Patch24:	%{name}-rfc2047-long-string.patch
Patch25:	%{name}-spf-reset.patch
Patch26:	%{name}-smtp-close-pending.patch
Patch27:	%{name}-dmarc-ruf-control-chars.patch
Patch28:	%{name}-local-scan-dlerror.patch
Patch29:	%{name}-smtp-rcptdomainmax-skip.patch
Patch30:	%{name}-smtp-rcpt-timeout-loss.patch
Patch31:	%{name}-local-scan-spool-offset.patch
Patch32:	%{name}-spool-mbox-wireformat.patch
URL:		https://www.exim.org/
%{?with_sasl:BuildRequires:	cyrus-sasl-devel >= 2.1.0}
BuildRequires:	db-devel
%{?with_hiredis:BuildRequires:	hiredis-devel}
%{?with_json:BuildRequires:	jansson-devel}
BuildRequires:	libidn-devel
BuildRequires:	libidn2-devel
%{?with_spf:BuildRequires:	libspf2-devel >= 1.2.5-2}
%{?with_lmdb:BuildRequires:	lmdb-devel}
%{?with_mysql:BuildRequires:	mysql-devel}
%{?with_ldap:BuildRequires:	openldap-devel >= 2.3.0}
BuildRequires:	openssl-devel >= 0.9.7d
BuildRequires:	pam-devel
BuildRequires:	pcre2-8-devel
BuildRequires:	perl-File-FcntlLock
BuildRequires:	perl-devel >= 1:5.6.0
%{?with_pgsql:BuildRequires:	postgresql-devel}
BuildRequires:	readline-devel
BuildRequires:	rpm >= 4.4.9-56
BuildRequires:	rpm-perlprov >= 4.1-13
BuildRequires:	rpmbuild(macros) >= 1.268
%{?with_sqlite:BuildRequires:	sqlite3-devel}
%{?with_whoson:BuildRequires:	whoson-devel}
%if "%{pld_release}" != "ac"
BuildRequires:	xorg-lib-libX11-devel
BuildRequires:	xorg-lib-libXaw-devel
%else
BuildRequires:	XFree86-devel
%endif
Requires(post):	/bin/hostname
Requires(post):	fileutils
Requires(post,preun):	/sbin/chkconfig
Requires(postun):	/usr/sbin/groupdel
Requires(postun):	/usr/sbin/userdel
Requires(pre):	/bin/id
Requires(pre):	/usr/bin/getgid
Requires(pre):	/usr/sbin/groupadd
Requires(pre):	/usr/sbin/useradd
Requires:	findutils
# unversioned: another package may provide this instead
Requires:	%{name}-sendmail
Requires:	pam >= 0.79.0
Requires:	publicsuffix-list
Requires:	rc-scripts
Requires:	which
Provides:	group(exim)
Provides:	smtpdaemon
Provides:	user(exim)
Obsoletes:	exipick < 20100323.1
Obsoletes:	smtpdaemon
Conflicts:	logrotate < 3.8.3
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Smail like Mail Transfer Agent with single configuration file.
Features: flexible retry algorithms, header & envelope rewriting,
multiple deliveries down single connection or multiple deliveries in
parallel, regular expressions in configuration parameters, file
lookups, supports sender and/or reciever verification, selective
relaying, supports virtual domains, built-in mail filtering and can be
configured to drop root privilleges when possible.

%description -l pl.UTF-8
Agent transferu poczty (MTA) z pojedynczym plikiem konfiguracyjnym.
Jego zalety: świetne algorytmy, możliwość przepisywania nagłówków &
koperty, wielokrotne dostarczanie poczty podczas jednego połączenia
lub równoległe dostarczanie poczty, wyrażenia regularne w parametrach
konfiguracyjnych, weryfikacja nadawcy i/lub odbiorcy, selektywne
relayowanie, wsparcie dla wirtualnych domen, wbudowany system filtrów,
możliwość odrzucania praw roota kiedy jest to możliwe.

%description -l pt_BR.UTF-8
O exim é um agente de transporte de correio eletrônico (MTA),
desenvolvido na Universidade de Cambridge para uso em sistemas Unix
conectados a Internet. Similar em estilo ao smail 3, suas facilidades
são mais extensivas e em particular ele tem opções para verificação do
remetente e destinatário, para recusar mensagens de máquinas, redes ou
remetentes específicos.

%package sendmail
Summary:	Sendmail compatibility interface for Exim
Summary(pl.UTF-8):	Interfejs zgodności z sendmailem dla Exima
Group:		Networking/Daemons/SMTP
# loop with the main package is intentional; rpm breaks it during ordering
Requires:	%{name} = %{epoch}:%{version}-%{release}

%description sendmail
The sendmail compatibility links, /usr/sbin/sendmail and
/usr/lib/sendmail. Split into their own package so another package can
provide them instead.

%description sendmail -l pl.UTF-8
Dowiązania zgodności z sendmailem: /usr/sbin/sendmail i
/usr/lib/sendmail. Wydzielone do osobnego pakietu, aby mógł ich
dostarczyć inny pakiet.

%package X11
Summary:	X11 based Exim administration tool
Summary(pl.UTF-8):	Narzędzia administracyjne exima dla X11
Summary(pt_BR.UTF-8):	Monitor X11 para o exim
Group:		X11/Applications

%description X11
X11 based monitor & administration utility for the Exim Mail Transfer
Agent.

%description X11 -l pl.UTF-8
Bazujące na X11 narzędzia dla Exima - monitor i program
administracyjny.

%description X11 -l pt_BR.UTF-8
O monitor exim é um suplemento opcional ao pacote exim. Ele mostra
informações sobre o processamento do exim em uma janela X11. O
administrador pode executar uma série de ações de controle a partir
desta interface.

%package devel
Summary:	Header files for Exim
Summary(pl.UTF-8):	Pliki nagłówkowe dla Exima
Group:		Development/Libraries
Requires:	%{name} = %{epoch}:%{version}-%{release}

%description devel
Header files for Exim.

%description devel -l pl.UTF-8
Pliki nagłówkowe dla Exima.

%global	dynamic_type	yes
%{?with_dynamic:%global dynamic_type 2}

%prep
%setup -q -a1 -a7
#%%patch -P100 -p2
%patch -P0 -p1
%patch -P1 -p1
%patch -P2 -p1

%patch -P4 -p1
%patch -P5 -p1
%patch -P6 -p1
%patch -P7 -p2
%patch -P8 -p1
%patch -P9 -p1
%patch -P10 -p1
%patch -P11 -p1
%patch -P12 -p1
%patch -P13 -p1
%patch -P14 -p1
%patch -P15 -p1
%patch -P16 -p1
%patch -P17 -p1
%patch -P18 -p1
%patch -P19 -p1
%patch -P20 -p1
%patch -P21 -p1
%patch -P22 -p1
%patch -P23 -p1
%patch -P24 -p1
%patch -P25 -p1
%patch -P26 -p1
%patch -P27 -p1
%patch -P28 -p1
%patch -P29 -p1
%patch -P30 -p1
%patch -P31 -p1
%patch -P32 -p1

# fixup version
sed -i 's/^[[:space:]]*#define[[:space:]]\+EXIM_RELEASE_VERSION[[:space:]]\+".*"/#define EXIM_RELEASE_VERSION "%{version}"/' src/version.h
sed -i 's/^EXIM_RELEASE_VERSION=".*"/EXIM_RELEASE_VERSION="%{version}"/' src/version.sh

install %{SOURCE4} exim4.conf
install %{SOURCE14} doc/config.samples.tar.bz2
install -d Local
cat << 'EOF' >> Local/Makefile-Linux
CC=%{__cc}
CUSTOM_CFLAGS=%{rpmcppflags} %{rpmcflags}
CFLAGS_DYNAMIC=-shared -rdynamic -fPIC %{rpmldflags}
# exim links via LFLAGS; its LDFLAGS is for libraries only
LFLAGS=%{rpmldflags}
LOOKUP_CDB=yes
LOOKUP_PSL=yes
XLFLAGS=-L%{_prefix}/X11R6/%{_lib}
X11_LD_LIB=%{_prefix}/X11R6/%{_lib}
%{?with_dynamic:LOOKUP_MODULE_DIR=%{_libdir}/%{name}/modules}
EXPERIMENTAL_ARC=yes
EXPERIMENTAL_DCC=yes
EXPERIMENTAL_DSN_INFO=yes
EXPERIMENTAL_NMH=yes
EXPERIMENTAL_QUEUEFILE=yes
#EXPERIMENTAL_SPF_PERL=yes
EXPERIMENTAL_XCLIENT=yes
SUPPORT_DANE=yes
SUPPORT_DSCP=yes
SUPPORT_I18N=yes
SUPPORT_I18N_PC=libidn
SUPPORT_I18N_2008=yes
SUPPORT_I18N_2008_PC=libidn2
SUPPORT_MOVE_FROZEN_MESSAGES=yes
SUPPORT_PROXY=yes
%if %{with dmarc}
EXPERIMENTAL_DMARC_NATIVE=yes
%endif
%if %{with spf}
SUPPORT_SPF=yes
LOOKUP_LIBS+=-lspf2
%endif
%if %{with hiredis}
LOOKUP_REDIS=yes
LOOKUP_LIBS+=-lhiredis
%endif
%if %{with mysql}
LOOKUP_MYSQL=%{dynamic_type}
# for dynamic
LOOKUP_MYSQL_INCLUDE=-I%{_includedir}/mysql
LOOKUP_MYSQL_LIBS=-lmysqlclient
# for static
LOOKUP_INCLUDE+=-I%{_includedir}/mysql
LOOKUP_LIBS+=-lmysqlclient
%endif
%if %{with pgsql}
LOOKUP_PGSQL=%{dynamic_type}
# for dynamic
LOOKUP_PGSQL_INCLUDE=-I%{_includedir}/pgsql
LOOKUP_PGSQL_LIBS=-lpq
# for static
LOOKUP_INCLUDE+=-I%{_includedir}/pgsql
LOOKUP_LIBS+=-lpq
%endif
%if %{with sqlite}
LOOKUP_SQLITE=%{dynamic_type}
# for dynamic
LOOKUP_SQLITE_LIBS=-lsqlite3
# for static
LOOKUP_LIBS+=-lsqlite3
%endif
%if %{with whoson}
LOOKUP_WHOSON=%{dynamic_type}
# for dynamic
LOOKUP_WHOSON_LIBS=-lwhoson
# for static
LOOKUP_LIBS+=-lwhoson
%endif
%if %{with sasl}
AUTH_CYRUS_SASL=yes
LOOKUP_LIBS+=-lsasl2
%endif
%if %{with ldap}
LOOKUP_LDAP=%{dynamic_type}
LDAP_LIB_TYPE=OPENLDAP2
# for dynamic
LOOKUP_LDAP_LIBS=-lldap -llber
# for static
LOOKUP_LIBS+=-lldap -llber
%endif
%if %{with lmdb}
LOOKUP_LMDB=%{dynamic_type}
# for dynamic
LOOKUP_LMDB_LIBS=-llmdb
# for static
LOOKUP_LIBS+=-llmdb
%endif
%if %{with json}
LOOKUP_JSON=%{dynamic_type}
# for dynamic
LOOKUP_JSON_LIBS=-ljansson
# for static
LOOKUP_LIBS+=-ljansson
%endif
HAVE_LOCAL_SCAN=yes
DLOPEN_LOCAL_SCAN=yes
EOF

# have to be after Local/Makefile-Linux creation
cp -f src/EDITME Local/Makefile
cp -f exim_monitor/EDITME Local/eximon.conf

%build
%{__make} -e \
	FULLECHO=''

%if %{with tests}
sh %{SOURCE17} build-Linux-*/exim %{version}
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_sysconfdir}/{exim,mail}
install -d $RPM_BUILD_ROOT/etc/{cron.daily,logrotate.d,rc.d/init.d,sysconfig,pam.d,security}
install -d $RPM_BUILD_ROOT{%{_bindir},%{_sbindir},%{_mandir}/man8,/usr/lib}
install -d $RPM_BUILD_ROOT%{_var}/{spool/exim/{db,input,msglog},log/{archive,}/exim,mail}
install -d $RPM_BUILD_ROOT{%{_desktopdir},%{_pixmapsdir}}
install -d $RPM_BUILD_ROOT%{_libdir}/%{name}/modules

install build-Linux-*/exim{,_fixdb,_tidydb,_dbmbuild,on.bin,_dumpdb,_lock} \
	build-Linux-*/exi{cyclog,next,what} %{SOURCE10} \
	build-Linux-*/{exigrep,exiqgrep,exipick,eximstats,exim_msgdate,exiqsumm} \
	util/unknownuser.sh \
	$RPM_BUILD_ROOT%{_bindir}
install build-Linux-*/eximon.bin $RPM_BUILD_ROOT%{_bindir}
install build-Linux-*/eximon $RPM_BUILD_ROOT%{_bindir}
%if %{with dynamic}
install build-Linux-*/dynmodules/*.so $RPM_BUILD_ROOT%{_libdir}/%{name}/modules
%endif

install %{SOURCE5} .
install %{SOURCE3} $RPM_BUILD_ROOT/etc/cron.daily
install %{SOURCE12} $RPM_BUILD_ROOT/etc/sysconfig/%{name}
install %{SOURCE2} $RPM_BUILD_ROOT/etc/rc.d/init.d/%{name}
install %{SOURCE11} $RPM_BUILD_ROOT/etc/logrotate.d/%{name}
install exim4.conf $RPM_BUILD_ROOT%{_sysconfdir}/mail/exim.conf
install {doc,man}/*.8 $RPM_BUILD_ROOT%{_mandir}/man8
install %{SOURCE9} $RPM_BUILD_ROOT%{_sysconfdir}/mail/aliases
install %{SOURCE15} $RPM_BUILD_ROOT/etc/pam.d/smtp

ln -sf %{_bindir}/exim $RPM_BUILD_ROOT%{_sbindir}/sendmail
ln -sf %{_bindir}/exim $RPM_BUILD_ROOT/usr/lib/sendmail
ln -sf %{_bindir}/exim $RPM_BUILD_ROOT%{_sbindir}/mailq
ln -sf %{_bindir}/exim $RPM_BUILD_ROOT%{_sbindir}/rsmtp
ln -sf %{_bindir}/exim $RPM_BUILD_ROOT%{_sbindir}/rmail
ln -sf %{_bindir}/exim $RPM_BUILD_ROOT%{_sbindir}/runq

install %{SOURCE6} $RPM_BUILD_ROOT%{_desktopdir}
install %{SOURCE16} $RPM_BUILD_ROOT%{_pixmapsdir}

install -d $RPM_BUILD_ROOT%{_includedir}/%{name}
install src/{local_scan,store,mytypes}.h $RPM_BUILD_ROOT%{_includedir}/%{name}
install build-Linux-*/config.h $RPM_BUILD_ROOT%{_includedir}/%{name}

touch $RPM_BUILD_ROOT%{_sysconfdir}/exim/trusted_configs

touch $RPM_BUILD_ROOT%{_var}/log/exim/{main,reject,panic,process}.log

touch $RPM_BUILD_ROOT/etc/security/blacklist.smtp

%clean
rm -rf $RPM_BUILD_ROOT

%pre
%groupadd -g 79 exim
%useradd -u 79 -d /var/spool/exim -s /bin/false -c "Exim pseudo user" -g exim exim

%post
umask 022
/sbin/chkconfig --add %{name}
# %config(noreplace) leaves a locally modified file with its old group
if [ -L /etc/mail/exim.conf ]; then
	echo "warning: /etc/mail/exim.conf is a symlink, its group left alone;" >&2
	echo "         exim needs the target readable by group exim (0640 root:exim)." >&2
else
	chgrp exim /etc/mail/exim.conf
fi
%service %{name} restart "exim daemon"

if [ ! -f /etc/mail/mailname ]; then
	rm -f /etc/mail/mailname && hostname -f > /etc/mail/mailname
fi
newaliases

%preun
if [ "$1" = "0" ]; then
	%service exim stop
	/sbin/chkconfig --del %{name}
fi

%postun
if [ "$1" = "0" ]; then
	%userremove exim
	%groupremove exim
fi

%files
%defattr(644,root,root,755)
%doc README* NOTICE LICENCE analyse-log-errors doc/{ChangeLog,NewStuff,dbm.discuss.txt,filter.txt,spec.txt,OptionLists.txt,experimental-spec.txt} build-Linux-*/transport-filter.pl
%doc exim-html-*/exim-html-current/doc/html
%dir %{_sysconfdir}/exim
%attr(640,root,exim) %config(noreplace) %verify(not md5 mtime size) %{_sysconfdir}/exim/trusted_configs
%dir %{_sysconfdir}/mail
# group exim so a binary setuid to that user can read it; the group has no members
%attr(640,root,exim) %config(noreplace) %verify(not md5 mtime size) %{_sysconfdir}/mail/exim.conf
%config(noreplace) %verify(not md5 mtime size) %{_sysconfdir}/mail/aliases
%attr(754,root,root) /etc/cron.daily/exim.cron.db
%attr(640,root,root) %config(noreplace) %verify(not md5 mtime size) /etc/logrotate.d/exim
%attr(640,root,root) %config(noreplace) %verify(not md5 mtime size) /etc/pam.d/smtp
%attr(754,root,root) /etc/rc.d/init.d/exim
%attr(640,root,root) %config(noreplace) %verify(not md5 mtime size) /etc/security/blacklist.smtp
%config(noreplace) %verify(not md5 mtime size) /etc/sysconfig/exim
%attr(4755,root,root) %{_bindir}/exim
%attr(755,root,root) %{_bindir}/exim_*
%attr(755,root,root) %{_bindir}/exinext
%attr(755,root,root) %{_bindir}/exiwhat
%attr(755,root,root) %{_bindir}/exicyclog
%attr(755,root,root) %{_bindir}/exigrep
%attr(755,root,root) %{_bindir}/exipick
%attr(755,root,root) %{_bindir}/exiqgrep
%attr(755,root,root) %{_bindir}/eximstats
%attr(755,root,root) %{_bindir}/exiqsumm
%attr(755,root,root) %{_bindir}/unknownuser.sh
%attr(755,root,root) %{_bindir}/newaliases
%attr(755,root,root) %{_sbindir}/mailq
%attr(755,root,root) %{_sbindir}/rmail
%attr(755,root,root) %{_sbindir}/rsmtp
%attr(755,root,root) %{_sbindir}/runq
%attr(750,exim,root) %dir %{_var}/log/exim
%attr(750,exim,root) %dir %{_var}/log/archive/exim
%attr(640,exim,root) %ghost %{_var}/log/exim/*
%attr(770,root,exim) %dir %{_var}/spool/exim
%attr(750,exim,exim) %dir %{_var}/spool/exim/db
%attr(700,exim,root) %dir %{_var}/spool/exim/input
%attr(750,exim,root) %dir %{_var}/spool/exim/msglog
%if %{with dynamic}
%dir %{_libdir}/%{name}
%dir %{_libdir}/%{name}/modules
%if %{with mysql}
%{_libdir}/%{name}/modules/mysql_lookup.so
%endif
%if %{with pgsql}
%{_libdir}/%{name}/modules/pgsql_lookup.so
%endif
%if %{with sqlite}
%{_libdir}/%{name}/modules/sqlite_lookup.so
%endif
%if %{with whoson}
%{_libdir}/%{name}/modules/whoson_lookup.so
%endif
%if %{with json}
%{_libdir}/%{name}/modules/json_lookup.so
%endif
%if %{with ldap}
%{_libdir}/%{name}/modules/ldap_lookup.so
%endif
%if %{with lmdb}
%{_libdir}/%{name}/modules/lmdb_lookup.so
%endif
%endif
%{_mandir}/man8/exicyclog.8*
%{_mandir}/man8/exigrep.8*
%{_mandir}/man8/exim.8*
%{_mandir}/man8/exim_*.8*
%{_mandir}/man8/eximstats.8*
%{_mandir}/man8/exinext.8*
%{_mandir}/man8/exiqsumm.8*
%{_mandir}/man8/exiwhat.8*

%files sendmail
%defattr(644,root,root,755)
%attr(755,root,root) %{_sbindir}/sendmail
%attr(755,root,root) /usr/lib/sendmail

%files X11
%defattr(644,root,root,755)
%attr(755,root,root) %{_bindir}/eximon
%attr(755,root,root) %{_bindir}/eximon.bin
%{_desktopdir}/eximon.desktop
%{_pixmapsdir}/eximon.png
%{_mandir}/man8/eximon.8*

%files devel
%defattr(644,root,root,755)
%{_includedir}/%{name}
