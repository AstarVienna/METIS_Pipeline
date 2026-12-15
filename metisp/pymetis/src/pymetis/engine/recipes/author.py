"""
This file is part of the METIS Pipeline.
Copyright (C) 2024 European Southern Observatory

This program is free software; you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation; either version 2 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program; if not, write to the Free Software
Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA
"""

from typing import Iterable, NamedTuple


class Author(NamedTuple):
    """
    One author of a recipe: who, and for which institute or consortium the work was done.
    There is deliberately no e-mail address: a recipe outlives its authors' addresses,
    and the contact for the whole pipeline is `Recipe._email`.
    """
    name: str
    affiliation: str

    def __str__(self) -> str:
        return f"{self.name} ({self.affiliation})"


def format_authors(authors: Iterable[Author]) -> str:
    """ The single string pyesorex shows as the author of a recipe. """
    return ", ".join(str(author) for author in authors)
