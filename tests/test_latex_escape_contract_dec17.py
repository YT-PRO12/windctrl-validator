from windctrl.reporting import latex_escape


def test_latex_escape_maps_all_special_characters():
    source = r"\&%$#_{}~^"
    expected = (
        r"\textbackslash{}\&\%\$\#\_\{\}"
        r"\textasciitilde{}\textasciicircum{}"
    )
    assert latex_escape(source) == expected


def test_latex_escape_stringifies_non_string_values_without_losing_unicode():
    assert latex_escape(None) == "None"
    assert latex_escape(42) == "42"
    assert latex_escape("Jaipur — भारत") == "Jaipur — भारत"