%global tl_name scheme-context
%global tl_revision 79578

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	ConTeXt scheme
Group:		Publishing
URL:		https://www.ctan.org/pkg/scheme-context
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/scheme-context.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(almfixed)
Requires:	texlive(antt)
Requires:	texlive(circuitikz)
Requires:	texlive(cm-unicode)
Requires:	texlive(collection-context)
Requires:	texlive(collection-metapost)
Requires:	texlive(concmath-otf)
Requires:	texlive(context-animation)
Requires:	texlive(context-calendar-examples)
Requires:	texlive(context-collating-marks)
Requires:	texlive(context-cyrillicnumbers)
Requires:	texlive(context-filter)
Requires:	texlive(context-gnuplot)
Requires:	texlive(context-handlecsv)
Requires:	texlive(context-letter)
Requires:	texlive(context-mathsets)
Requires:	texlive(context-pocketdiary)
Requires:	texlive(context-simpleslides)
Requires:	texlive(context-squares)
Requires:	texlive(context-sudoku)
Requires:	texlive(context-transliterator)
Requires:	texlive(context-vim)
Requires:	texlive(context-visualcounter)
Requires:	texlive(dejavu)
Requires:	texlive(ebgaramond)
Requires:	texlive(erewhon)
Requires:	texlive(erewhon-math)
Requires:	texlive(euler-math)
Requires:	texlive(fontawesome)
Requires:	texlive(garamond-math)
Requires:	texlive(iwona)
Requires:	texlive(kpfonts-otf)
Requires:	texlive(kurier)
Requires:	texlive(libertinus-fonts)
Requires:	texlive(lm)
Requires:	texlive(lm-math)
Requires:	texlive(lua-widow-control)
Requires:	texlive(marvosym)
Requires:	texlive(oldstandard)
Requires:	texlive(pennstander-otf)
Requires:	texlive(pgf)
Requires:	texlive(pgfplots)
Requires:	texlive(plex)
Requires:	texlive(poltawski)
Requires:	texlive(tex-gyre)
Requires:	texlive(tex-gyre-math)
Requires:	texlive(xcharter)
Requires:	texlive(xcharter-math)
Requires:	texlive(xits)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is the TeX Live scheme for installing ConTeXt. It's intended to
give essentially the same results as the ConTeXt standalone
distribution. In addition to collection-context, includes fonts and
other packages commonly used with ConTeXt. TeX Live uses the ConTeXt
repackaging as distributed from https://github.com/gucci-on-
fleek/context-packaging. See https://contextgarden.net and
https://pragma-ade.com for information about ConTeXt.

