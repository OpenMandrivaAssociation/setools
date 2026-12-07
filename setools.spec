# % global setools_pre_ver beta.1.8e09d95
# % global gitver f1e5b20

%global sepol_ver 2.8-1
%global selinux_ver 2.8-1

Name:           setools
Version:        4.7.1
Release:        2%{?setools_pre_ver:.%{setools_pre_ver}}
Summary:        Policy analysis tools for SELinux
Group:          Security
License:        GPLv2
URL:            https://github.com/SELinuxProject/setools/wiki
Source0:        https://github.com/SELinuxProject/setools/archive/%{version}%{?setools_pre_ver:-%{setools_pre_ver}}.tar.gz
Source1:        setools.pam
Source2:        apol.desktop
# dropped (no longer applies): Patch1:         0001-Do-not-use-Werror-during-build.patch
# dropped (no longer applies): Patch2:         0002-Do-not-export-use-setools.InfoFlowAnalysis-and-setoo.patch
# dropped (no longer applies): Patch3:         0003-bswap_-macros-are-defined-in-byteswap.h.patch
# dropped (no longer applies): Patch4:         0004-Add-support-for-SCTP-protocol.patch

Obsoletes:      setools < 4.0.0, setools-devel < 4.0.0
BuildRequires:  flex, bison
BuildRequires:  glibc-devel, gcc, git
BuildRequires:  libsepol-devel >= %{sepol_ver}
BuildRequires:	sepol-static-devel >= %{sepol_ver}
BuildRequires:	pkgconfig(libselinux)
BuildRequires:  qt5-qtbase-devel
BuildRequires:	swig
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(cython) >= 3

# BuildArch:      
Requires:       python-%{name} = %{EVRD}

%description
SETools is a collection of graphical tools, command-line tools, and
Python modules designed to facilitate SELinux policy analysis.

%package     console
Summary:     Policy analysis command-line tools for SELinux
License:     GPLv2
Requires:    python-setools = %{EVRD}
Requires:    libselinux >= %{selinux_ver}

%description console
SETools is a collection of graphical tools, command-line tools, and
libraries designed to facilitate SELinux policy analysis.

This package includes the following console tools:

  sechecker    Check a policy against a configuration.
  sediff       Compare two policies to find differences.
  seinfo       List policy components.
  sesearch     Search rules (allow, type_transition, etc.)


%package     console-analyses
Summary:     Policy analysis command-line tools for SELinux
License:     GPLv2
Requires:    python-setools = %{EVRD}
Requires:    libselinux >= %{selinux_ver}
Requires:    python-networkx

%description console-analyses
SETools is a collection of graphical tools, command-line tools, and
libraries designed to facilitate SELinux policy analysis.

This package includes the following console tools:

  sedta        Perform domain transition analyses.
  seinfoflow   Perform information flow analyses.


%package     -n python-setools
Summary:     Policy analysis tools for SELinux
Obsoletes:   setools-libs < 4.0.0
%rename      python3-setools
Requires:    python-setuptools

%description -n python-setools
SETools is a collection of graphical tools, command-line tools, and
Python modules designed to facilitate SELinux policy analysis.

%package     mcp
Summary:     Policy analysis MCP server for SELinux
Group:       Security
License:     GPLv2
Requires:    python-setools = %{EVRD}

%description mcp
MCP server that exposes SELinux policy analysis to clients.
The server imports the fastmcp module when it starts.

%package     gui
Summary:     Policy analysis graphical tools for SELinux
Requires:    python-setools = %{EVRD}
Requires:    python-qt5
Requires:    python-networkx

%description gui
SETools is a collection of graphical tools, command-line tools, and
Python modules designed to facilitate SELinux policy analysis.

%prep
%autosetup -p 1 -S git

%build
CFLAGS="%{optflags}" python setup.py build

%install
rm -rf %{buildroot}%{_bindir}
python setup.py install --root %{buildroot}

%check
%if %{?_with_check:1}%{!?_with_check:0}
python setup.py test
%endif


%files

%files console
%{_bindir}/sechecker
%{_bindir}/sediff
%{_bindir}/seinfo
%{_bindir}/sesearch
%{_mandir}/man1/sechecker*
%{_mandir}/man1/sediff*
%{_mandir}/man1/seinfo*
%{_mandir}/man1/sesearch*
%{_mandir}/ru/man1/sediff*
%{_mandir}/ru/man1/seinfo*
%{_mandir}/ru/man1/sesearch*

%files console-analyses
%{_bindir}/sedta
%{_bindir}/seinfoflow
%{_mandir}/man1/sedta*
%{_mandir}/man1/seinfoflow*
%{_mandir}/ru/man1/sedta*
%{_mandir}/ru/man1/seinfoflow*

%files -n python-setools
%license COPYING COPYING.GPL COPYING.LGPL
%{python_sitearch}/setools
%{python_sitearch}/setools-*

%files mcp
%{_bindir}/setools-mcp

%files gui
%{_bindir}/apol
%{python_sitearch}/setoolsgui
%{_mandir}/man1/apol*
%{_mandir}/ru/man1/apol*
