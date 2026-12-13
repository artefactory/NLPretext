# GNU Lesser General Public License v3.0 only
# Copyright (C) 2020 Artefact
# licence-information@artefact.com
#
# This program is free software; you can redistribute it and/or
# modify it under the terms of the GNU Lesser General Public
# License as published by the Free Software Foundation; either
# version 3 of the License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
# Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public License
# along with this program; if not, write to the Free Software Foundation,
# Inc., 51 Franklin Street, Fifth Floor, Boston, MA  02110-1301, USA.
import pytest
from nlpretext.token.preprocess import remove_special_caracters_from_tokenslist
from nlpretext.token.preprocess import remove_tokens_with_nonletters


@pytest.mark.parametrize(
    "input_tokens, expected_tokens",
    [
        (["foo", "bar", "124", "34euros"], ["foo", "bar"]),
        (["café", "été", "naïve", "résumé", "über"], ["café", "été", "naïve", "résumé", "über"]),
        (["café", "été"], ["café", "été"]),
        (["日本語", "Привет", "ελληνικά"], ["日本語", "Привет", "ελληνικά"]),
        (["café2", "été-été", "l'été", "foo_bar", "é#"], []),
    ],
)
def test_remove_tokens_with_nonletters_keeps_accented_and_non_latin_letters(
    input_tokens, expected_tokens
):
    assert remove_tokens_with_nonletters(input_tokens) == expected_tokens


@pytest.mark.parametrize(
    "input_tokens, expected_tokens",
    [
        (["foo", "bar", "---", "'s", "#"], ["foo", "bar", "'s"]),
        (["é", "à", "ç"], ["é", "à", "ç"]),
        (["日本語", "Привет", "٣"], ["日本語", "Привет", "٣"]),
        (["---", "_", "...", "¿?", "—"], []),
    ],
)
def test_remove_special_caracters_from_tokenslist_keeps_non_ascii_letters_and_digits(
    input_tokens, expected_tokens
):
    assert remove_special_caracters_from_tokenslist(input_tokens) == expected_tokens
