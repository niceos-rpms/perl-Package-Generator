# RU: Опциональные расширенные тесты (xt/*). Включаются только если явно разрешить.
# EN: Optional extra tests (xt/*). Enabled only when explicitly allowed.
%bcond_with perl_Package_Generator_enables_extra_test

Name:           perl-Package-Generator
Version:        1.106
Release:        1%{?dist}
Summary:        Generate new packages quickly and easily
Summary(ru):    Быстрое создание новых Perl-пакетов

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Package-Generator
Source0:        https://cpan.metacpan.org/modules/by-module/Package/Package-Generator-%{version}.tar.gz

# RU: Мета-информация НАЙС.ОС (обязательные поля).
# EN: NiceOS metadata (mandatory fields).
Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Carp)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.30
BuildRequires:  perl(Params::Util) >= 0.11
BuildRequires:  perl(Scalar::Util)
BuildRequires:  perl(strict)
BuildRequires:  perl(Test::More) >= 0.96
BuildRequires:  perl(warnings)

%if %{with perl_Package_Generator_enables_extra_test}
# RU: Расширенные тесты (xt/*) — обычно author/release проверки.
# EN: Extra tests (xt/*) — typically author/release checks.
BuildRequires:  perl(Test::Pod) >= 1.41
%endif

# RU: Явные runtime-зависимости (не полагаемся только на автогенераторы).
# EN: Explicit runtime deps (do not rely solely on auto-generators).
Requires:       perl(Carp)
Requires:       perl(Scalar::Util)

%description
Package::Generator lets you quickly and easily construct new Perl packages at
runtime. It generates unused package names and initializes package data when
provided, which is handy for dynamic class generation, wrappers, and temporary
namespaces.

%description -l ru
Package::Generator — утилитный модуль для быстрого и удобного создания новых
Perl-пакетов (namespace) “на лету”. Он подбирает неиспользуемые имена пакетов и
инициализирует данные (если они переданы), что удобно при динамической генерации
классов, обёрток и временных пространств имён во время выполнения.

%prep
%setup -q -n Package-Generator-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__rm} -rf %{buildroot}
%make_install
find %{buildroot} -type f -name .packlist -delete

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test
%if %{with perl_Package_Generator_enables_extra_test}
# RU: Прогоняем дополнительные тесты из xt/.
# EN: Run additional tests from xt/.
%{__make} test TEST_FILES="$(find xt/ -name '*.t' -print | sort | tr '\n' ' ')"
%endif

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 1.106-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
